'use client'
import { useMemo, useState } from 'react'
import { L, useT } from '@/components/I18n'
import { Head, LoadState } from '@/components/Shell'
import { Stamp } from '@/components/Stamp'
import { AiText } from '@/components/AiText'
import { Mini } from '@/components/Mini'
import { Choice, Rich } from '@/components/Rich'
import { PassageView, QuestionView, Verdict } from '@/components/Question'
import { describe, describeMock } from '@/lib/advice'
import { byId, byIdKk, dirsOf, faceOf, inside, topicName } from '@/lib/catalog'
import { useExams } from '@/lib/exams'
import { ieltsBands, isEmpty, isRight } from '@/lib/grade'
import { mockByKey, mockFiles } from '@/lib/mocks'
import { percent, useStore } from '@/lib/store'
import type { Answer, Passage, Question } from '@/lib/types'
import { useMockFiles } from '@/lib/useCourse'
import { Hard } from './Mocks'
import { build } from './MockRun'

type Row = { course: string; lang: string; q: Question; p?: Passage; i: number; a: Answer | undefined; ok: boolean }

export function ResultView({ id }: { id: string }) {
  const { t, date, list: join } = useT()
  const { mocks, hydrated } = useStore()
  const { ex: ui } = useExams()
  const m = mocks.find((x) => x.id === id)
  const kk = Boolean(m?.kk)
  const ex = m ? (kk ? byIdKk : byId) : ui
  const courses = useMemo(() => (m ? (m.subs?.map((s) => s.course) ?? [m.course]) : []), [m])
  const def = useMemo(() => (m?.key ? mockByKey(m.key, courses, ex) : null), [m, courses, ex])
  const [show, setShow] = useState<'wrong' | 'all'>('wrong')
  const [every, setEvery] = useState(false)
  const { data, error, retry } = useMockFiles(def ? mockFiles(def.courses, def.n, kk) : null)
  const rows = useMemo<Row[]>(() => (def && data && m ? build(def, data, ex, m.parts).flatMap((s) => s.items).map((x, i) => { const a = m.answers?.[x.q.id] as Answer | undefined; return { ...x, i, a, ok: isRight(x.q, a) } }) : []), [def, data, m, ex])
  if (!m || !byId[m.course]) return hydrated ? <div className="empty"><h1>{t('notFound')}</h1><L className="btn" href="/results">{t('results.title')}</L></div> : <p className="muted">{t('loading')}</p>
  const face = m.subs ? faceOf(dirsOf(courses)[0], ex) : ex[m.course]
  const subs = m.subs ?? [{ course: m.course, score: m.score, max: m.max, topics: m.topics ?? {} }]
  const topics = subs.flatMap((s) => Object.entries(s.topics).map(([k, [a, b]]) => ({ course: s.course, k, a, b, p: a / b, lost: b - a })))
  const costly = topics.filter((x) => x.lost > 0).sort((x, y) => y.lost - x.lost || x.p - y.p).slice(0, 3)
  const solid = topics.filter((x) => x.p >= 0.8).sort((x, y) => y.p - x.p || y.b - x.b).slice(0, 3)
  const mins = Math.max(1, Math.round((m.secs ?? 0) / 60))
  const blank = rows.filter((r) => r.q.k !== 'open' && isEmpty(r.a)).length
  const bands = m.course === 'ielts' ? ieltsBands(m.topics ?? {}).map((x) => `${ex.ielts.units[x.unit].name} ${x.band}`) : []
  const note = bands.length ? t('results.bandNote', { n: join(...bands) }) : ex[m.course].track === 'SAT' || ex[m.course].track === 'AP' ? t('results.rawNote') : null
  const list = rows.filter((r) => show === 'all' || (!r.ok && r.q.k !== 'open') || r.q.k === 'open')
  const name = (x: { course: string; k: string }) => <><span lang={ex[x.course].lang}>{topicName(ex[x.course], x.k)}</span>{m.subs && <span className="small muted" lang={ex[x.course].lang}>, {inside(ex[x.course])}</span>}</>
  return (
    <>
      <nav className="small" style={{ marginBottom: '0.75rem' }}><L href="/results">{t('results.title')}</L></nav>
      <div style={{ display: 'grid', gridTemplateColumns: 'minmax(0,1fr) auto', gap: '1.25rem', alignItems: 'start' }}>
        <Head title={<span lang={face.lang}>{face.title}{def && <>, {t('mock.paper', { n: def.n }).toLocaleLowerCase()}</>}</span>}>
          <p className="num score">{m.score}<span className="muted">/{m.max}</span></p>
          <p style={{ display: 'flex', flexWrap: 'wrap', gap: '0.3rem 1rem', alignItems: 'center' }}>{m.d && <span className={`lvl l${m.d}`}><Hard d={m.d} />{t(`q.d${m.d}`)}</span>}<span>{join(`${percent(m)}%`, date(m.at), t('minutes', { n: mins }))}</span></p>{note && <p className="small">{note}</p>}
        </Head>
        <Stamp exam={face} mark={`${m.score}`} width="clamp(6rem, 18vw, 9rem)" />
      </div>

      <section className="airmail stack" aria-labelledby="sum" style={{ gap: '1.1rem' }}>
        <h2 id="sum">{t('results.main')}</h2>
        {m.subs && <ul className="subs">{m.subs.map((s) => <li key={s.course}><span lang={ex[s.course].lang}>{inside(ex[s.course])}</span><b className="num">{s.score}/{s.max}</b><span className="bar"><i style={{ width: `${(100 * s.score) / Math.max(1, s.max)}%` }} /></span></li>)}</ul>}
        {costly.length > 0 && <div><h3>{t('results.lost')}</h3><ul className="rich facts">{costly.map((x) => <li key={x.course + x.k}>{name(x)}: <b className="num">{x.a}/{x.b}</b>. <L href={`/course/${x.course}/${x.k}`}>{t('results.practise')}</L></li>)}</ul></div>}
        {solid.length > 0 && <div><h3>{t('results.solid')}</h3><ul className="rich facts">{solid.map((x) => <li key={x.course + x.k}>{name(x)}: <b className="num">{x.a}/{x.b}</b></li>)}</ul></div>}
        {blank > 0 && <p>{t('results.blank', { n: blank })}</p>}
        <p>{t(percent(m) >= 80 ? 'results.nextUp' : percent(m) >= 50 ? 'results.nextSame' : 'results.nextDown')}</p>
        {rows.length > 0 && <AiText mode="review" save={m.id} label={t('ai.review')} data={() => describeMock(m, ex, rows)} />}
      </section>

      <section className="sect" aria-labelledby="bt"><h2 id="bt">{t('results.byTopic')}</h2>
        <ul className="list">{[...topics].sort((x, y) => x.p - y.p || y.b - x.b).slice(0, every ? undefined : 6).map((x) => <li key={x.course + x.k}><div className="item" style={{ gridTemplateColumns: 'minmax(0,1fr) auto' }}>
          <span>{name(x)}</span><span className="num" style={{ fontWeight: 650 }}>{x.a}/{x.b}</span>
          <span className="bar" title={`${Math.round(x.p * 100)}%`}><i style={{ width: `${x.p * 100}%` }} /></span>
          {x.p < 0.75 ? <L className="small" href={`/course/${x.course}/${x.k}`}>{t('results.practise')}<span className="vh">: {topicName(ex[x.course], x.k)}</span></L> : <span />}</div></li>)}</ul>
        {topics.length > 6 && !every && <div><button type="button" className="btn line" onClick={() => setEvery(true)}>{t('results.every', { n: topics.length })}</button></div>}</section>

      {def && <section className="sect" aria-labelledby="rv"><div className="between"><div><h2 id="rv">{t('results.review')}</h2><p className="muted" style={{ marginTop: '0.35rem' }}>{t('results.reviewText')}</p></div>
        <div className="chips" role="radiogroup" aria-label={t('bank.status')}>{(['wrong', 'all'] as const).map((v) => <button key={v} type="button" role="radio" aria-checked={show === v} className="chip" onClick={() => setShow(v)}>{t(v === 'wrong' ? 'bank.wrong' : 'all')}</button>)}</div></div>
        {!data ? <LoadState error={error} retry={retry} /> : list.length ? <ol className="reviews">{list.map((r) => <Review key={r.q.id} r={r} kk={kk} save={`${m.id}/${r.i}`} title={topicName(ex[r.course], r.q.t)} exam={ex[r.course]} />)}</ol> : <p className="toast">{t('results.clean')}</p>}
      </section>}
    </>
  )
}

function Review({ r, kk, save, title, exam }: { r: Row; kk: boolean; save: string; title: string; exam: { title: string } }) {
  const { t, lang } = useT()
  const [open, setOpen] = useState(false)
  const { q, p, a, ok, course } = r
  const state = q.k === 'open' ? 'self' : ok ? 'ok' : isEmpty(a) ? 'blank' : 'no'
  return (
    <li><details onToggle={(e) => setOpen(e.currentTarget.open)}><summary><b className="num">{r.i + 1}</b><span className={`state ${state}`}>{t(state === 'self' ? 'q.selfCheck' : state === 'ok' ? 'q.right' : state === 'blank' ? 'results.noAnswer' : 'q.wrong')}</span><span lang={r.lang}>{title}</span></summary>
      {open && <div className="stack" style={{ gap: '1.25rem', paddingBlock: '1rem 1.5rem' }}>
        {p && <details><summary>{t('q.passage')}{p.title && `: ${p.title}`}</summary><PassageView p={p} lang={r.lang} /></details>}
        <QuestionView q={q} lang={r.lang} value={a} onChange={() => {}} shown />
        {q.k === 'open' ? <>{a ? <div className="passage"><p className="small muted">{t('results.your')}</p><p className={q.e.includes('```') ? 'mono' : ''} style={{ whiteSpace: 'pre-wrap' }}>{String(a)}</p></div> : null}<div className="aside" lang={r.lang}><Rich text={q.e} /></div><ul className="rich facts" lang={r.lang}>{q.a.map((x) => <li key={x}><Choice text={x} /></li>)}</ul></> : <Verdict q={q} value={a} lang={r.lang} />}
        <AiText mode="question" save={save} label={t('ai.simpler')} data={() => describe(exam, title, q, a, p?.text || p?.audio?.map((x) => x[1]).join('\n'))} />
        {q.k !== 'open' && <Mini course={course} lang={r.lang} kk={kk} q={q} />}
      </div>}</details></li>
  )
}
