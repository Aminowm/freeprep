'use client'
import { useRouter } from 'next/navigation'
import { useCallback, useEffect, useMemo, useRef, useState } from 'react'
import { L, useT } from '@/components/I18n'
import { Head, LoadState } from '@/components/Shell'
import { Icon } from '@/components/Icons'
import { PassageView, QuestionView } from '@/components/Question'
import { OpenTask } from '@/components/OpenTask'
import { Rich } from '@/components/Rich'
import { Choose } from '@/components/Dirs'
import { dirsOf, faceOf, inside } from '@/lib/catalog'
import { useExams } from '@/lib/exams'
import { isEmpty, isRight, maxPoints, points } from '@/lib/grade'
import { mockByKey, mockFiles, runKey, type MockDef } from '@/lib/mocks'
import { useStore, type Mock } from '@/lib/store'
import type { Answer, MockData, Passage, Question } from '@/lib/types'
import { getJson, useMockFiles } from '@/lib/useCourse'
import { Hard } from './Mocks'

type Run = { sec: number; at: number; ends: number; began: number; used: number; answers: Record<string, Answer>; marked: string[]; /** Chosen sections, if the exam has a choice. */ parts?: number[] }
type Item = { course: string; lang: string; q: Question; p?: Passage }
/** What the clock runs over. In the ЕНТ it is the whole exam, and the subjects are tabs inside it. */
type Section = { title: string; lang: string; minutes: number; items: Item[]; tabs: { title: string; lang: string; from: number }[] }
const read = (k: string): Run | null => { try { return JSON.parse(localStorage.getItem(k) ?? 'null') } catch { return null } }

export function MockRun({ id }: { id: string }) {
  const { t, n } = useT()
  const courses = useStore((s) => s.courses)
  const hydrated = useStore((s) => s.hydrated)
  const { ex, kk } = useExams()
  const m = useMemo(() => mockByKey(id, courses, ex), [id, courses, ex])
  const key = runKey(id)
  const { data, error, retry } = useMockFiles(m ? mockFiles(m.courses, m.n, kk) : null)
  const [run, setRun] = useState<Run | null>(null)
  const [saved, setSaved] = useState<Run | null>(null)
  const before = useStore((s) => (m?.opt ? s.mocks.findLast((x) => x.course === m.courses[0] && x.parts)?.parts : undefined))
  const [ticked, setTicked] = useState<number[] | null>(null)
  useEffect(() => setSaved(read(key)), [key])
  useEffect(() => { if (run) try { localStorage.setItem(key, JSON.stringify(run)) } catch { /* private mode */ } }, [run, key])
  const sections = useMemo(() => (m && data ? build(m, data, ex, run?.parts) : []), [m, data, ex, run?.parts])
  // The snow and the side menu would only distract here.
  useEffect(() => { const h = document.documentElement; if (run) h.dataset.exam = ''; else delete h.dataset.exam; return () => { delete h.dataset.exam } }, [run])
  if (!m) return hydrated ? <Choose /> : <p className="muted">{t('loading')}</p>
  const dir = dirsOf(m.courses)[0]
  const face = faceOf(dir, ex)
  if (!data) return <LoadState error={error} retry={retry} />
  const [first, least, most] = m.opt ?? [m.parts.length, 0, 0]
  const extra = ticked ?? before?.filter((i) => i >= first) ?? []
  const ready = extra.length >= least && extra.length <= most
  const begin = () => setRun({ sec: 0, at: 0, began: Date.now(), ends: Date.now() + (m.joint ? m.minutes : m.parts[0].minutes) * 6e4, used: 0, answers: {}, marked: [], ...(m.opt ? { parts: [...m.parts.keys()].filter((i) => i < first || extra.includes(i)) } : {}) })
  const info = (p: MockDef['parts'][number]) => <><span lang={ex[p.course].lang} style={{ fontWeight: 600 }}>{p.title}</span><span className="num">{t('questions', { n: p.n })}{!m.joint && <>, {t('minutes', { n: p.minutes })}</>}</span></>
  if (!run) return (
    <>
      <nav className="small" style={{ marginBottom: '0.75rem' }}><L href={`/mock?dir=${dir.id}`}>{t('mock.title')}</L></nav>
      <Head title={t('mock.paper', { n: m.n })}><p style={{ display: 'flex', flexWrap: 'wrap', gap: '0.4rem 1rem', alignItems: 'center' }}><span lang={face.lang}>{m.full || !dir.bundle ? face.title : ex[m.courses[0]].title}</span><span className={`lvl l${m.d}`}><Hard d={m.d} />{t(`q.d${m.d}`)}</span></p></Head>
      <ul className="list" style={{ maxWidth: '40rem' }}>{m.parts.slice(0, first).map((p, i) => <li key={i}><div className="item" style={{ gridTemplateColumns: '1fr auto' }}>{info(p)}</div></li>)}</ul>
      {m.opt && <fieldset className="choice">
        <legend>{least ? <>{t('mock.choose', { n: most })} <span className="num" aria-live="polite">{t('of', { a: extra.length, b: most })}</span></> : t('mock.optional')}</legend>
        <ul className="list">{m.parts.slice(first).map((p, j) => { const i = first + j, on = extra.includes(i); return <li key={i}><label className="item" style={{ gridTemplateColumns: 'auto 1fr auto' }}><input type="checkbox" checked={on} disabled={!on && extra.length >= most} onChange={() => setTicked(on ? extra.filter((x) => x !== i) : [...extra, i])} />{info(p)}</label></li> })}</ul>
      </fieldset>}
      {m.joint && <p style={{ marginTop: '1rem' }}>{t('mock.joint', { n: n(m.minutes) })}</p>}
      <ul className="rich facts" style={{ marginBlock: '1.5rem' }}><li>{t('mock.rule1')}</li><li>{t('mock.rule2')}</li><li>{t('mock.rule3')}</li><li>{t(`mock.note${m.d}`)}</li><li>{t('mock.rule4')}</li></ul>
      <div className="row">
        {saved && <button type="button" className="btn go big" onClick={() => setRun(saved)}>{t('mock.resume')}</button>}
        <button type="button" className={`btn big ${saved ? 'line' : 'go'}`} disabled={!ready} onClick={begin}>{t('mock.begin')}</button>
      </div>
    </>
  )
  return <Player key={run.sec} m={m} kk={kk} sections={sections} run={run} setRun={setRun} done={() => { try { localStorage.removeItem(key) } catch { /* private mode */ } }} />
}

export function build(m: MockDef, data: MockData[], ex: ReturnType<typeof useExams>['ex'], take?: number[]): Section[] {
  const all = data.flatMap((d, i) => d.parts.map((p) => ({ course: m.courses[i], title: p.title, minutes: p.minutes, items: p.items.map((q): Item => ({ course: m.courses[i], lang: ex[m.courses[i]].lang, q, p: q.p ? d.passages[q.p] : undefined })) })))
  const parts = take ? all.filter((_, i) => take.includes(i)) : all
  if (!m.joint) return parts.map((p) => ({ title: p.title, lang: ex[p.course].lang, minutes: p.minutes, items: p.items, tabs: [] }))
  let from = 0
  const tabs = parts.map((p) => { const x = { title: inside(ex[p.course]), lang: ex[p.course].lang, from }; from += p.items.length; return x })
  return [{ title: tabs[0].title, lang: tabs[0].lang, minutes: m.minutes, items: parts.flatMap((p) => p.items), tabs }]
}

function Player({ m, kk, sections, run, setRun, done }: { m: MockDef; kk: boolean; sections: Section[]; run: Run; setRun: (r: Run) => void; done: () => void }) {
  const { t, lang } = useT()
  const router = useRouter()
  const addMock = useStore((s) => s.addMock)
  const sec = sections[run.sec]
  const { course, lang: qLang, q, p } = sec.items[run.at]
  const [left, setLeft] = useState(() => Math.max(0, run.ends - Date.now()))
  const sheet = useExams().ex[course].ref
  const ask = useRef<HTMLDialogElement>(null)
  const over = useRef(false)
  const box = useRef<HTMLDivElement>(null)

  const finish = useCallback(() => {
    if (over.current) return
    over.current = true
    const used = run.used + Math.min(sec.minutes * 60, Math.round((Date.now() - (run.ends - sec.minutes * 6e4)) / 1000))
    if (run.sec + 1 < sections.length) return setRun({ ...run, sec: run.sec + 1, at: 0, used, ends: Date.now() + sections[run.sec + 1].minutes * 6e4 })
    const all = sections.flatMap((x) => x.items)
    const subs = m.courses.map((c) => {
      const topics: Record<string, [number, number]> = {}
      let score = 0, max = 0
      for (const { q: x } of all.filter((i) => i.course === c)) {
        // Written answers have no automatic mark, so they stay out of the score.
        if (x.k === 'open') continue
        const got = points(x, run.answers[x.id]), top = maxPoints(x)
        score += got; max += top
        const o = (topics[x.t] ??= [0, 0]); o[0] += got; o[1] += top
      }
      return { course: c, score, max, topics }
    })
    const mid = `${m.key}-${run.began}`
    const whole = subs.length > 1 ? { score: subs.reduce((a, x) => a + x.score, 0), max: subs.reduce((a, x) => a + x.max, 0), subs } : { score: subs[0].score, max: subs[0].max, topics: subs[0].topics }
    const rec: Mock = { id: mid, course: m.courses[0], key: m.key, d: m.d, at: Date.now(), secs: used, answers: run.answers, ...(kk ? { kk: 1 as const } : {}), ...(run.parts ? { parts: run.parts } : {}), ...whole }
    addMock(rec, all.filter(({ q: x }) => x.k !== 'open' && !isEmpty(run.answers[x.id])).map(({ course: c, q: x }) => ({ c, t: x.t, id: x.id, right: isRight(x, run.answers[x.id]) })))
    done()
    router.replace(`/${lang}/results/${mid}`)
  }, [run, sec, sections, m, kk, addMock, done, router, lang, setRun])

  useEffect(() => {
    const i = setInterval(() => { const x = Math.max(0, run.ends - Date.now()); setLeft(x); if (x === 0) finish() }, 500)
    return () => clearInterval(i)
  }, [run.ends, finish])
  const go = (at: number) => { setRun({ ...run, at }); box.current?.scrollIntoView({ block: 'start' }) }
  const secs = Math.ceil(left / 1000), h = Math.floor(secs / 3600)
  const items = sec.items
  const empty = items.filter((x) => isEmpty(run.answers[x.q.id])).length
  const marked = run.marked.includes(q.id)
  const tab = sec.tabs.findLastIndex((x) => run.at >= x.from)
  const from = tab < 0 ? 0 : sec.tabs[tab].from, to = tab < 0 ? items.length : (sec.tabs[tab + 1]?.from ?? items.length)
  const last = sections.length === run.sec + 1
  const put = (a: Answer) => setRun({ ...run, answers: { ...run.answers, [q.id]: a } })
  return (
    <div className="stack" ref={box} style={{ scrollMarginTop: '4rem' }}>
      <header className="exambar">
        <div><p style={{ fontWeight: 700 }} lang={qLang}>{tab < 0 ? sec.title : sec.tabs[tab].title}</p>{sections.length > 1 && <p className="small muted">{t('mock.section', { a: run.sec + 1, b: sections.length })}</p>}</div>
        <div className="row"><span className="num clock" role="timer" aria-label={t('mock.timeLeft')} data-low={secs <= 300 || undefined}>{h > 0 && `${h}:`}{String(Math.floor(secs / 60) % 60).padStart(h ? 2 : 1, '0')}:{String(secs % 60).padStart(2, '0')}</span>
          <button type="button" className="btn line" onClick={() => ask.current?.showModal()}>{t(last ? 'mock.finishAll' : 'mock.finishSection')}</button></div>
      </header>
      {sec.tabs.length > 0 && <div className="tabs" role="tablist">{sec.tabs.map((x, i) => <button key={i} type="button" role="tab" aria-selected={i === tab} lang={x.lang} onClick={() => go(x.from)}>{x.title}</button>)}</div>}
      <div className={`split ${p ? 'has' : ''}`}>
        {p && <PassageView key={q.p} p={p} lang={qLang} exam />}
        <div className="stack">
          <div className="between"><p className="num" style={{ fontWeight: 650 }}>{t('of', { a: run.at - from + 1, b: to - from })}</p>
            <span className="row" style={{ gap: 0 }}>{sheet && <Sheet key={course} course={course} />}<button type="button" className="btn quiet" aria-pressed={marked} onClick={() => setRun({ ...run, marked: marked ? run.marked.filter((x) => x !== q.id) : [...run.marked, q.id] })}><Icon name="flag" />{marked ? t('mock.marked') : t('mock.mark')}</button></span></div>
          <QuestionView key={q.id} q={q} lang={qLang} value={run.answers[q.id]} onChange={put} />
          {q.k === 'open' && <OpenTask key={q.id} q={q} lang={qLang} exam onText={(x) => put(x.trim() ? x : null)} onDone={() => {}} />}
          <div className="row"><button type="button" className="btn line" disabled={run.at === 0} onClick={() => go(run.at - 1)}>{t('back')}</button>
            {run.at + 1 < items.length ? <button type="button" className="btn" onClick={() => go(run.at + 1)}>{t('next')}</button> : <button type="button" className="btn" onClick={() => ask.current?.showModal()}>{t(last ? 'mock.finishAll' : 'mock.finishSection')}</button>}</div>
        </div>
      </div>
      <nav className="qgrid" aria-label={t('questions', { n: to - from })}>
        {items.slice(from, to).map(({ q: x }, i) => { const has = !isEmpty(run.answers[x.id]), f = run.marked.includes(x.id), at = from + i; return (
          <button key={x.id} type="button" className={`num ${has ? 'has' : ''} ${f ? 'flag' : ''}`} aria-current={at === run.at ? 'step' : undefined} aria-label={`${i + 1}${has ? '' : `, ${t('results.noAnswer')}`}${f ? `, ${t('mock.marked')}` : ''}`} onClick={() => go(at)}>{i + 1}</button>) })}
      </nav>
      <dialog ref={ask} className="sheet" aria-labelledby="fin"><div className="stack"><h2 id="fin">{t(last ? 'mock.finishAllAsk' : 'mock.finishAsk')}</h2>{empty > 0 && <p>{t('mock.unanswered', { n: empty })}</p>}
        <div className="row"><button type="button" className="btn" onClick={() => { ask.current?.close(); finish() }}>{t(last ? 'mock.finishAll' : 'mock.finishSection')}</button><button type="button" className="btn line" onClick={() => ask.current?.close()}>{t('mock.keep')}</button></div></div></dialog>
    </div>
  )
}

/** The sheet with formulas that the real exam gives as well. */
function Sheet({ course }: { course: string }) {
  const { t } = useT()
  const box = useRef<HTMLDialogElement>(null)
  const [text, setText] = useState('')
  const [bad, setBad] = useState(false)
  const show = () => { setBad(false); box.current?.showModal(); getJson<{ text: string }>(`/data/ref/${course}.json`).then((x) => setText(x.text), () => setBad(true)) }
  return <>
    <button type="button" className="btn quiet" aria-haspopup="dialog" onClick={show}><Icon name="learn" />{t('mock.ref')}</button>
    <dialog ref={box} className="sheet ref" aria-labelledby="ref" onClick={(e) => { if (e.target === box.current) box.current?.close() }}><div className="stack">
      <div className="between"><h2 id="ref">{t('mock.ref')}</h2><button type="button" className="btn line" onClick={() => box.current?.close()}>{t('close')}</button></div>
      <p className="small muted">{t('mock.refAbout')}</p>
      {text ? <div lang="en"><Rich text={text} /></div> : <p className="muted" role="status">{t(bad ? 'loadError' : 'loading')}</p>}
    </div></dialog>
  </>
}
