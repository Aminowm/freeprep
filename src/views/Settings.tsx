'use client'
import { useRef, useState, type ReactNode } from 'react'
import { L, useT } from '@/components/I18n'
import { Icon } from '@/components/Icons'
import { Head, LangSelect } from '@/components/Shell'
import { Tour } from '@/components/Tour'
import { signOut, useAccount, useSignIn, wipeAccount } from '@/lib/account'
import { faceOf } from '@/lib/catalog'
import { useDirs, useExams } from '@/lib/exams'
import { emptyProgress, mergeProgress, snapshot, useStore, type Progress } from '@/lib/store'
import { UI, useUi } from '@/lib/ui'

const PARTS = [['look', 'theme'], ['study', 'learn'], ['privacy', 'lock'], ['account', 'account']] as const

/** One place for everything that can be changed. Each change works at once, so there is no Save button. */
export function Settings() {
  const { t, n } = useT()
  const ui = useUi()
  const s = useStore()
  const dirs = useDirs()
  const { ex } = useExams()
  const tour = useRef<HTMLDialogElement>(null)
  const [again, setAgain] = useState(0)
  return (
    <>
      <Head title={t('nav.settings')} lead={t('set.lead')} />
      <nav className="setnav" aria-label={t('nav.settings')}>{PARTS.map(([id, icon]) => <a key={id} href={`#${id}`}><Icon name={icon} />{t(`set.${id}`)}</a>)}</nav>

      <Part id="look" title={t('set.look')}>
        <Row name={t('language')} text={t('set.langText')}><LangSelect compact /></Row>
        <Row name={t('theme')}><Pick label={t('theme')} value={ui.theme} set={(theme) => ui.put({ theme })} options={[['auto', t('theme.auto')], ['light', t('theme.light')], ['dark', t('theme.dark')]]} /></Row>
        <Row name={t('set.bright')} text={t('set.brightText')}>
          <span className="slider"><Icon name="theme" /><input type="range" min={50} max={100} step={5} aria-label={t('set.bright')} aria-valuetext={`${ui.bright}%`} value={ui.bright} onChange={(e) => ui.put({ bright: Number(e.target.value) })} /><output className="num">{ui.bright}%</output></span>
        </Row>
        <Row name={t('set.size')}><Pick label={t('set.size')} value={ui.size} set={(size) => ui.put({ size })} options={[[90, t('set.size1')], [100, t('set.size2')], [112, t('set.size3')], [125, t('set.size4')]]} /></Row>
        <Row name={t('set.snow')} text={t('set.snowText')}><Pick label={t('set.snow')} value={ui.snow} set={(snow) => ui.put({ snow })} options={[['auto', t('set.snowAuto')], ['on', t('set.on')], ['off', t('set.off')]]} /></Row>
        <Row name={t('set.calm')} text={t('set.calmText')}><Switch label={t('set.calm')} on={ui.calm} set={(calm) => ui.put({ calm })} /></Row>
      </Part>

      <Part id="study" title={t('set.study')}>
        <Row name={t('learn.mine')} text={dirs.length ? dirs.map((d) => faceOf(d, ex).short).join(', ') : t('learn.empty')}><L className="btn line" href="/courses">{t('learn.change')}</L></Row>
        {dirs.some((d) => d.id === 'ENT') && <Row name={t('set.ent')} text={t('set.entText')}><Pick label={t('set.ent')} value={ui.ent} set={(ent) => ui.put({ ent })} options={[['auto', t('set.entAuto')], ['kk', 'Қазақша'], ['ru', 'Русский']]} /></Row>}
        <Row name={t('learn.weekGoal')}><Pick label={t('learn.weekGoal')} value={s.weekGoal} set={s.setWeekGoal} options={[30, 60, 100, 200].map((x) => [x, n(x)] as const)} /></Row>
        {dirs.map((d) => { const f = faceOf(d, ex); return <Row key={d.id} name={<>{t('set.date')}: <span lang={f.lang}>{f.title}</span></>}><input type="date" className="input" aria-label={`${t('set.date')}: ${f.title}`} value={s.dates[d.id] ?? ''} onChange={(e) => s.setDate(d.id, e.target.value)} /></Row> })}
      </Part>

      <Privacy />
      <Me />
      <p style={{ marginTop: '2rem' }} className="row"><button type="button" className="btn line" onClick={() => { setAgain(again + 1); tour.current?.showModal() }}>{t('set.tour')}</button><button type="button" className="btn quiet" onClick={() => ui.put(UI)}>{t('set.reset')}</button></p>
      <dialog ref={tour} className="sheet" aria-label={t('set.tour')} onClick={(e) => e.target === tour.current && tour.current?.close()}><Tour key={again} onDone={() => tour.current?.close()} /></dialog>
    </>
  )
}

function Privacy() {
  const { t } = useT()
  const ui = useUi()
  const { user } = useAccount()
  const signIn = useSignIn()
  const { replace, reset } = useStore()
  const file = useRef<HTMLInputElement>(null)
  const ask = useRef<HTMLDialogElement>(null)
  const [note, setNote] = useState<{ text: string; bad?: boolean } | null>(null)
  const save = () => {
    const a = document.createElement('a')
    a.href = URL.createObjectURL(new Blob([JSON.stringify({ app: 'freeprep', version: 1, ...snapshot() }, null, 1)], { type: 'application/json' }))
    a.download = 'freeprep.json'
    a.click()
    setTimeout(() => URL.revokeObjectURL(a.href), 1000)
  }
  const load = async (f: File | undefined) => {
    if (!f) return
    try {
      const x = JSON.parse(await f.text()) as Progress & { app?: string }
      if (x.app !== 'freeprep' || !Array.isArray(x.courses) || !Array.isArray(x.mocks) || typeof x.stats !== 'object') throw new Error('format')
      const { app: _app, ...rest } = x
      void _app
      replace({ ...mergeProgress(snapshot(), { ...emptyProgress, ...rest }), at: Date.now() })
      setNote({ text: t('acc.imported') })
    } catch { setNote({ text: t('acc.importBad'), bad: true }) }
  }
  const wipe = async () => {
    ask.current?.close()
    if (!(await wipeAccount().catch(() => false))) return setNote({ text: t('loadError'), bad: true })
    try { for (const k of Object.keys(localStorage)) if (/^(ai|mock):/.test(k)) localStorage.removeItem(k) } catch { /* private mode */ }
    reset()
    setNote({ text: t('acc.deleted') })
  }
  return (
    <Part id="privacy" title={t('set.privacy')}>
      <div className="setrow wide"><p>{t('acc.privacy')}</p><ul className="rich facts"><li>{t(signIn ? 'set.stored1' : 'set.stored1local')}</li><li>{t('set.stored2')}</li><li>{t('set.stored3')}</li></ul></div>
      <Row name={t('set.ai')} text={t('set.aiText')}><Switch label={t('set.ai')} on={ui.ai} set={(ai) => ui.put({ ai })} /></Row>
      <Row name={t('set.copy')} text={t('set.copyText')}><span className="row"><button type="button" className="btn line" onClick={save}>{t('acc.export')}</button><button type="button" className="btn line" onClick={() => file.current?.click()}>{t('acc.import')}</button></span>
        <input ref={file} type="file" accept="application/json,.json" hidden onChange={(e) => { void load(e.target.files?.[0]); e.target.value = '' }} /></Row>
      <Row name={t(user ? 'set.deleteAccount' : 'acc.delete')} text={t('set.deleteText')}><button type="button" className="btn line danger" onClick={() => ask.current?.showModal()}>{t('set.delete')}</button></Row>
      {note && <p className={`toast ${note.bad ? 'bad' : ''}`} role="status">{note.text}</p>}
      <dialog ref={ask} className="sheet" aria-labelledby="del"><div className="stack"><h2 id="del">{t('acc.deleteAsk')}</h2><div className="row">
        <button type="button" className="btn danger" onClick={() => void wipe()}>{t('set.delete')}</button><button type="button" className="btn line" onClick={() => ask.current?.close()}>{t('cancel')}</button></div></div></dialog>
    </Part>
  )
}

function Me() {
  const { t } = useT()
  const { user, state } = useAccount()
  const signIn = useSignIn()
  const { profile, setProfile } = useStore()
  return (
    <Part id="account" title={t('set.account')}>
      <Row name={t('join.name')}><input className="input" maxLength={40} aria-label={t('join.name')} autoComplete="given-name" value={profile?.name ?? ''} onChange={(e) => setProfile({ name: e.target.value })} /></Row>
      <Row name={t('join.grade')}><Pick label={t('join.grade')} value={profile?.grade ?? 0} set={(grade) => setProfile({ grade })} options={[7, 8, 9, 10, 11, 12, 13].map((g) => [g, g > 12 ? t('join.gradeDone') : String(g)] as const)} /></Row>
      {user ? <Row name={user.email ?? ''} text={state === 'saving' ? t('acc.syncing') : state === 'error' ? t('acc.syncError') : t('acc.synced')}><button type="button" className="btn line" onClick={() => void signOut()}><Icon name="out" />{t('acc.signOut')}</button></Row>
        : <div className="setrow wide"><p className="muted">{t(signIn ? 'acc.local' : 'acc.off')}</p></div>}
    </Part>
  )
}

function Part({ id, title, children }: { id: string; title: string; children: ReactNode }) {
  return <section id={id} className="setpart" aria-labelledby={`${id}-h`}><h2 id={`${id}-h`}>{title}</h2><div className="setbox">{children}</div></section>
}
function Row({ name, text, children }: { name: ReactNode; text?: ReactNode; children: ReactNode }) {
  return <div className="setrow"><div><p className="setname">{name}</p>{text && <p className="small muted">{text}</p>}</div><div className="setctl">{children}</div></div>
}
function Pick<T extends string | number>({ label, value, set, options }: { label: string; value: T; set: (v: T) => void; options: readonly (readonly [T, string])[] }) {
  return <div className="seg" role="radiogroup" aria-label={label}>{options.map(([v, name]) => <button key={v} type="button" role="radio" aria-checked={v === value} onClick={() => set(v)}>{name}</button>)}</div>
}
function Switch({ label, on, set }: { label: string; on: boolean; set: (v: boolean) => void }) {
  return <button type="button" role="switch" className="switch" aria-checked={on} aria-label={label} onClick={() => set(!on)}><i /></button>
}
