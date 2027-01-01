'use client'
import { useSearchParams } from 'next/navigation'
import { useEffect, useMemo, useState } from 'react'
import { L, useT } from '@/components/I18n'
import { Head } from '@/components/Shell'
import { Stamp } from '@/components/Stamp'
import { Links } from '@/components/Links'
import { Choose, DirTabs } from '@/components/Dirs'
import { dirTrack, faceOf, inside } from '@/lib/catalog'
import { useDirs, useExams } from '@/lib/exams'
import { resources } from '@/lib/library'
import { mocksOf, runKey, type MockDef, type MockState } from '@/lib/mocks'
import { percent, useStore } from '@/lib/store'

type Status = 'all' | 'new' | 'going' | 'done'
type Sort = 'number' | 'level' | 'recent' | 'low'

export function Mocks() {
  const { t, n, list, date } = useT()
  const s = useStore()
  const dirs = useDirs()
  const { ex } = useExams()
  const want = useSearchParams().get('dir')
  const [picked, setPicked] = useState(want ?? '')
  const dir = dirs.find((d) => d.id === picked) ?? dirs[0]
  const [status, setStatus] = useState<Status>('all')
  const [level, setLevel] = useState(0)
  const [type, setType] = useState('')
  const [sort, setSort] = useState<Sort>('number')
  const [going, setGoing] = useState<Set<string>>(new Set())
  const all = useMemo(() => (dir ? mocksOf(dir, ex) : []), [dir, ex])
  useEffect(() => { try { setGoing(new Set(all.filter((m) => localStorage.getItem(runKey(m.key))).map((m) => m.key))) } catch { /* private mode */ } }, [all])
  const states = useMemo(() => Object.fromEntries(all.map((m): [string, MockState] => {
    const mine = s.mocks.filter((x) => x.key === m.key)
    return [m.key, { state: going.has(m.key) ? 'going' : mine.length ? 'done' : 'new', last: mine.at(-1), best: mine.length ? Math.max(...mine.map(percent)) : undefined }]
  })), [all, s.mocks, going])
  if (!s.hydrated) return <><Head title={t('mock.title')} lead={t('mock.lead')} /><p className="muted">{t('loading')}</p></>
  if (!dir) return <><Head title={t('mock.title')} lead={t('mock.lead')} /><Choose /></>

  const types = dir.bundle ? [...(all.some((m) => m.full) ? [['full', t('mock.full')] as const] : []), ...dir.courses.filter((c) => ex[c].levels).map((c) => [c, inside(ex[c])] as const)] : []
  const kind = types.some(([k]) => k === type) ? type : ''
  const base = all.filter((m) => (!kind || (kind === 'full' ? m.full : m.courses[0] === kind && !m.full)) && (!level || m.d === level))
  const shown = base.filter((m) => status === 'all' || states[m.key].state === status)
  const at = (m: MockDef) => states[m.key].last?.at ?? 0
  if (sort === 'level') shown.sort((a, b) => a.d - b.d || a.n - b.n)
  if (sort === 'recent') shown.sort((a, b) => at(b) - at(a) || a.n - b.n)
  if (sort === 'low') shown.sort((a, b) => (states[a.key].best ?? 999) - (states[b.key].best ?? 999) || a.n - b.n)
  const done = all.flatMap((m) => s.mocks.filter((x) => x.key === m.key)).sort((a, b) => a.at - b.at)
  const face = faceOf(dir, ex)
  const official = resources.filter((r) => r.type === 'official' && (r.for.some((f) => dir.courses.includes(f)) || r.for.includes(dirTrack(dir))))
  const recent = done.slice(-3).map(percent)
  return (
    <>
      <Head title={t('mock.title')} lead={t('mock.lead')} />
      <DirTabs value={dir.id} set={(id) => { setPicked(id); setType('') }} />
      <section className="airmail mockhead" aria-label={face.title}>
        <Stamp exam={face} width="6rem" />
        <div><h2 lang={face.lang}>{face.title}</h2>
          {recent.length ? <p>{t('mock.average', { n: Math.round(recent.reduce((a, b) => a + b, 0) / recent.length), k: recent.length })}</p> : <p className="muted">{all.length ? t('mock.firstHint') : t('mock.soon')}</p>}</div>
        {all.length > 0 && <dl className="levels">{([1, 2, 3] as const).map((d) => <div key={d}><dt><Hard d={d} />{t(`q.d${d}`)}</dt><dd className="num">{t('of', { a: all.filter((m) => m.d === d && states[m.key].last).length, b: all.filter((m) => m.d === d).length })}</dd></div>)}</dl>}
      </section>
      {all.length > 0 && <>
        <div className="mockbar">
          <div className="tabs" role="tablist" aria-label={t('bank.status')}>{(['all', 'new', 'going', 'done'] as const).map((x) => <button key={x} type="button" role="tab" aria-selected={status === x} onClick={() => setStatus(x)}>{t(x === 'all' ? 'all' : `mock.${x}`)} <span className="num muted">{base.filter((m) => x === 'all' || states[m.key].state === x).length}</span></button>)}</div>
          <div className="row">
            <Drop label={t('q.difficulty')} value={level} set={(v) => setLevel(Number(v))} options={[[0, t('all')], [1, t('q.d1')], [2, t('q.d2')], [3, t('q.d3')]]} />
            {types.length > 1 && <Drop label={t('mock.type')} value={kind} set={setType} options={[['', t('all')], ...types]} />}
            <Drop label={t('mock.sort')} value={sort} set={(v) => setSort(v as Sort)} options={[['number', t('mock.byNumber')], ['level', t('mock.byLevel')], ['recent', t('mock.byRecent')], ['low', t('mock.byLow')]]} />
          </div>
        </div>
        {!shown.length && <p className="empty">{t('bank.none')}</p>}
        <ul className="mocks">{shown.map((m) => {
          const { state, last, best } = states[m.key]
          return (
            <li key={m.key} className="mock">
              <div className="between"><h3>{t('mock.paper', { n: m.n })}</h3><span className={`lvl l${m.d}`}><Hard d={m.d} />{t(`q.d${m.d}`)}</span></div>
              {dir.bundle && <p lang={m.full ? undefined : ex[m.courses[0]].lang}>{m.full ? t('mock.full') : inside(ex[m.courses[0]])}</p>}
              <p className="small muted">{list(t('questions', { n: n(m.questions) }), t('minutes', { n: m.minutes }), m.parts.length > 1 && t('mock.parts', { n: m.parts.length }))}</p>
              {last ? <div><p className="small">{t('mock.lastLine', { s: `${last.score}/${last.max}`, d: date(last.at, { day: 'numeric', month: 'short' }) })}</p><span className="bar" title={`${best}%`}><i style={{ width: `${best}%` }} /></span></div> : null}
              <div className="row">
                {state === 'going' ? <L className="btn go" href={`/mock/${m.key}`}>{t('continue')}<span className="vh"> {t('mock.paper', { n: m.n })}</span></L>
                  : state === 'done' ? <><L className="btn" href={`/results/${last!.id}`}>{t('mock.view')}<span className="vh"> {t('mock.paper', { n: m.n })}</span></L><L className="btn quiet" href={`/mock/${m.key}`}>{t('mock.again')}</L></>
                    : <L className="btn line" href={`/mock/${m.key}`}>{t('start')}<span className="vh"> {t('mock.paper', { n: m.n })}</span></L>}
              </div>
            </li>
          )
        })}</ul>
      </>}
      {official.length > 0 && <section className="sect" aria-labelledby="official"><div className="between"><h2 id="official">{t('mock.official')}</h2><L className="btn line" href={`/results?add=${dir.courses[0]}`}>{t('course.enterScore')}</L></div>
        <p className="muted" style={{ maxWidth: '62ch' }}>{t('course.officialText')}</p><Links items={official} /></section>}
    </>
  )
}

/** One, two or three marks, so the level does not depend on colour. */
export function Hard({ d }: { d: number }) {
  return <span className="hard" aria-hidden="true">{[1, 2, 3].map((i) => <i key={i} className={i <= d ? 'on' : ''} />)}</span>
}
function Drop<T extends string | number>({ label, value, set, options }: { label: string; value: T; set: (v: string) => void; options: readonly (readonly [T, string])[] }) {
  return <label className="drop"><span className="small muted">{label}</span><select className="select" value={value} onChange={(e) => set(e.target.value)}>{options.map(([v, name]) => <option key={v} value={v}>{name}</option>)}</select></label>
}
