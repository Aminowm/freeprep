'use client'
import { useSearchParams } from 'next/navigation'
import { useMemo, useState } from 'react'
import { L, useT } from '@/components/I18n'
import { Head, LoadState } from '@/components/Shell'
import { Practice } from '@/components/Practice'
import { Links } from '@/components/Links'
import { Choose, DirTabs } from '@/components/Dirs'
import { catalog, dirIdOf, dirTrack, faceOf, inside, topicsOf, type Dir } from '@/lib/catalog'
import { useDirs, useExams } from '@/lib/exams'
import { resources } from '@/lib/library'
import { useStore } from '@/lib/store'
import type { Question } from '@/lib/types'
import { pickSet, usePool, visible } from '@/lib/useCourse'

const total = catalog.reduce((a, e) => a + Object.values(e.bank ?? {}).reduce((x, y) => x + y, 0) + (e.levels?.length ?? 0) * (e.parts ?? []).reduce((x, m) => x + m.n, 0), 0)

export function Bank() {
  const { t, n } = useT()
  const hydrated = useStore((s) => s.hydrated)
  const dirs = useDirs()
  const sp = useSearchParams()
  const [picked, setPicked] = useState('')
  const asked = sp.get('course') ?? ''
  const dir = dirs.find((d) => d.id === (picked || (asked && dirIdOf(asked)))) ?? dirs[0]
  if (!hydrated || !dir) return <><Head title={t('bank.title')} lead={t('bank.lead', { n: n(total) })} />{hydrated ? <Choose /> : <p className="muted">{t('loading')}</p>}</>
  return <Sets key={dir.id} dir={dir} setDir={setPicked} first={dir.courses.includes(asked) ? asked : ''} firstTopic={sp.get('topic') ?? ''} />
}

function Sets({ dir, setDir, first, firstTopic }: { dir: Dir; setDir: (id: string) => void; first: string; firstTopic: string }) {
  const { t, n } = useT()
  const s = useStore()
  const { ex, kk } = useExams()
  const [course, setCourse] = useState(first || dir.courses.find((c) => ex[c].deep) || dir.courses[0])
  const e = ex[course] ?? ex[dir.courses[0]]
  const [topic, setTopic] = useState(firstTopic)
  const [level, setLevel] = useState(0)
  const [status, setStatus] = useState<'all' | 'new' | 'wrong'>('all')
  const [size, setSize] = useState(10)
  const [set, setSet] = useState<Question[] | null>(null)
  const { data, error, retry } = usePool(e.id, topic, kk)
  const taken = s.mocks.some((m) => m.course === e.id && m.topics)
  const pool = useMemo(() => (data ? visible(data.items, taken).filter((q) => (!topic || q.t === topic) && (!level || q.d === level) && (status === 'all' || (status === 'new' ? s.seen[q.id] === undefined : s.seen[q.id] === 0))) : []), [data, taken, topic, level, status, s.seen])
  const start = () => { setSet(pickSet(pool, size, useStore.getState().seen)); window.scrollTo({ top: 0 }) }

  if (set && data) return (
    <>
      <div className="between" style={{ marginBottom: '1.25rem' }}><p lang={e.lang} style={{ fontWeight: 650 }}>{e.title}</p><button type="button" className="btn line" onClick={() => setSet(null)}>{t('back')}</button></div>
      <Practice course={e.id} lang={e.lang} data={data} set={set} onAgain={() => (pool.length ? start() : setSet(null))} />
    </>
  )
  const banks = resources.filter((r) => r.type === 'official' || r.type === 'practice').filter((r) => r.for.includes(e.id) || r.for.includes(dirTrack(dir)))
  const face = faceOf(dir, ex)
  return (
    <>
      <Head title={t('bank.title')} lead={t('bank.lead', { n: n(total) })} />
      <DirTabs value={dir.id} set={setDir} />
      <form className="stack" style={{ gap: '1.5rem' }} onSubmit={(x) => { x.preventDefault(); start() }}>
        <div style={{ display: 'grid', gridTemplateColumns: 'repeat(auto-fit, minmax(min(100%, 17rem), 1fr))', gap: '1rem' }}>
          {dir.courses.length > 1 && <label className="field"><span>{t('bank.subject')}</span>
            <select className="select" value={e.id} onChange={(x) => { setCourse(x.target.value); setTopic('') }}>{dir.courses.map((id) => <option key={id} value={id}>{inside(ex[id])}</option>)}</select></label>}
          {e.deep && <label className="field"><span>{t('bank.topic')}</span>
            <select className="select" value={topic} onChange={(x) => setTopic(x.target.value)}>
              <option value="">{t('bank.allTopics')}</option>
              {e.units.map((u, i) => <optgroup key={i} label={u.name}>{topicsOf(e).filter((x) => x.unit === i).map((x) => <option key={x.id} value={x.id}>{x.name}</option>)}</optgroup>)}
            </select></label>}
        </div>
        {e.deep && <>
          <div style={{ display: 'flex', flexWrap: 'wrap', gap: '1.5rem 2.5rem' }}>
            <Pick legend={t('q.difficulty')} value={level} set={setLevel} options={[[0, t('all')], [1, t('q.d1')], [2, t('q.d2')], [3, t('q.d3')]]} />
            <Pick legend={t('bank.status')} value={status} set={setStatus} options={[['all', t('all')], ['new', t('bank.new')], ['wrong', t('bank.wrong')]]} />
            <Pick legend={t('bank.count')} value={size} set={setSize} options={[[5, '5'], [10, '10'], [20, '20'], [40, '40']]} />
          </div>
          {data ? <div className="row" style={{ gap: '1rem' }}><button className="btn go big" disabled={!pool.length}>{t('bank.begin')}</button><p role="status">{pool.length ? t('bank.found', { n: n(pool.length) }) : t('bank.none')}</p></div> : <LoadState error={error} retry={retry} />}
          {!taken && data?.items.some((q) => q.m) && <p className="small muted">{t('bank.mockNote')}</p>}
        </>}
        {!e.deep && <p className="muted">{t('topic.noPractice')}</p>}
      </form>
      <section className="sect" aria-labelledby="off"><div className="between"><h2 id="off">{t('bank.officialBanks')}: <span lang={face.lang}>{face.short}</span></h2><L href="/library">{t('nav.library')}</L></div><Links items={banks} /></section>
    </>
  )
}

function Pick<T extends string | number>({ legend, value, set, options }: { legend: string; value: T; set: (v: T) => void; options: [T, string][] }) {
  return (
    <fieldset><legend className="legend" style={{ marginBottom: '0.5rem' }}>{legend}</legend>
      <div className="chips" role="radiogroup" aria-label={legend}>{options.map(([v, name]) => <button key={v} type="button" role="radio" aria-checked={v === value} className="chip" onClick={() => set(v)}>{name}</button>)}</div></fieldset>
  )
}
