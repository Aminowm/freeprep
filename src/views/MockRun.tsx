'use client'
import { useRouter } from 'next/navigation'
import { useCallback, useEffect, useRef, useState } from 'react'
import { L, useT } from '@/components/I18n'
import { Head, LoadState } from '@/components/Shell'
import { Icon } from '@/components/Icons'
import { PassageView, QuestionView } from '@/components/Question'
import { byId } from '@/lib/catalog'
import { isEmpty, isRight, maxPoints, points } from '@/lib/grade'
import { useStore } from '@/lib/store'
import type { Answer, CourseData } from '@/lib/types'
import { useCourse } from '@/lib/useCourse'

type Run = { sec: number; at: number; ends: number; began: number; used: number; answers: Record<string, Answer>; marked: string[] }
const read = (k: string): Run | null => { try { return JSON.parse(localStorage.getItem(k) ?? 'null') } catch { return null } }

export function MockRun({ id }: { id: string }) {
  const { t } = useT()
  const e = byId[id]
  const key = `mock:${id}`
  const { data, error, retry } = useCourse(id)
  const [run, setRun] = useState<Run | null>(null)
  const [saved, setSaved] = useState<Run | null>(null)
  useEffect(() => setSaved(read(key)), [key])
  useEffect(() => { if (run) try { localStorage.setItem(key, JSON.stringify(run)) } catch { /* private mode */ } }, [run, key])
  if (!data) return <LoadState error={error} retry={retry} />
  if (!run) return (
    <>
      <nav className="small" style={{ marginBottom: '0.75rem' }}><L href={`/course/${id}`} lang={e.lang}>{e.title}</L></nav>
      <Head title={t('mock.before')} />
      <ul className="list" style={{ maxWidth: '40rem' }}>{data.mock.map((m, i) => <li key={i}><div className="item" style={{ gridTemplateColumns: '1fr auto' }}><span lang={e.lang} style={{ fontWeight: 600 }}>{m.title}</span><span className="num">{t('questions', { n: m.ids.length })}, {t('minutes', { n: m.minutes })}</span></div></li>)}</ul>
      <ul className="stack rich" style={{ marginBlock: '1.5rem', listStyle: 'disc', gap: '0.4rem' }}><li>{t('mock.rule1')}</li><li>{t('mock.rule2')}</li><li>{t('mock.rule3')}</li></ul>
      <div className="row">
        {saved && <button type="button" className="btn go big" onClick={() => setRun(saved)}>{t('mock.resume')}</button>}
        <button type="button" className={`btn big ${saved ? 'line' : 'go'}`} onClick={() => setRun({ sec: 0, at: 0, began: Date.now(), ends: Date.now() + data.mock[0].minutes * 6e4, used: 0, answers: {}, marked: [] })}>{t('mock.begin')}</button>
      </div>
    </>
  )
  return <Player key={run.sec} id={id} data={data} run={run} setRun={setRun} done={() => { try { localStorage.removeItem(key) } catch { /* private mode */ } }} />
}

function Player({ id, data, run, setRun, done }: { id: string; data: CourseData; run: Run; setRun: (r: Run) => void; done: () => void }) {
  const { t, lang } = useT()
  const e = byId[id]
  const router = useRouter()
  const addMock = useStore((s) => s.addMock)
  const m = data.mock[run.sec]
  const items = m.ids.map((x) => data.items.find((q) => q.id === x)!)
  const q = items[run.at]
  const [left, setLeft] = useState(() => Math.max(0, run.ends - Date.now()))
  const ask = useRef<HTMLDialogElement>(null)
  const over = useRef(false)
  const box = useRef<HTMLDivElement>(null)

  const finish = useCallback(() => {
    if (over.current) return
    over.current = true
    const used = run.used + Math.min(m.minutes * 60, Math.round((Date.now() - (run.ends - m.minutes * 6e4)) / 1000))
    if (run.sec + 1 < data.mock.length) return setRun({ ...run, sec: run.sec + 1, at: 0, used, ends: Date.now() + data.mock[run.sec + 1].minutes * 6e4 })
    const all = data.mock.flatMap((x) => x.ids).map((x) => data.items.find((y) => y.id === x)!)
    const topics: Record<string, [number, number]> = {}
    let score = 0, max = 0
    for (const x of all) {
      const got = points(x, run.answers[x.id]), top = maxPoints(x)
      score += got; max += top
      const o = (topics[x.t] ??= [0, 0]); o[0] += got; o[1] += top
    }
    const mid = `${id}-${run.began}`
    addMock({ id: mid, course: id, at: Date.now(), score, max, secs: used, topics, answers: run.answers }, all.filter((x) => !isEmpty(run.answers[x.id])).map((x) => ({ t: x.t, id: x.id, right: isRight(x, run.answers[x.id]) })))
    done()
    router.replace(`/${lang}/results/${mid}`)
  }, [run, m, data, id, addMock, done, router, lang, setRun])

  useEffect(() => {
    const i = setInterval(() => { const x = Math.max(0, run.ends - Date.now()); setLeft(x); if (x === 0) finish() }, 500)
    return () => clearInterval(i)
  }, [run.ends, finish])
  const go = (at: number) => { setRun({ ...run, at }); box.current?.scrollIntoView({ block: 'start' }) }
  const sec = Math.ceil(left / 1000)
  const empty = items.filter((x) => isEmpty(run.answers[x.id])).length
  const p = q.p ? data.passages[q.p] : undefined
  const marked = run.marked.includes(q.id)
  return (
    <div className="stack" ref={box} style={{ scrollMarginTop: '4rem' }}>
      <header className="between" style={{ position: 'sticky', top: 0, zIndex: 10, background: 'var(--bg)', paddingBlock: '0.6rem', borderBottom: '1px solid var(--line)' }}>
        <div><p style={{ fontWeight: 650 }} lang={e.lang}>{m.title}</p>{data.mock.length > 1 && <p className="small muted">{t('mock.section', { a: run.sec + 1, b: data.mock.length })}</p>}</div>
        <div className="row"><span className="num" role="timer" aria-label={t('mock.timeLeft')} style={{ font: '750 1.9rem/1 var(--display)', fontVariantNumeric: 'tabular-nums', color: sec <= 300 ? 'var(--bad)' : undefined }}>{Math.floor(sec / 60)}:{String(sec % 60).padStart(2, '0')}</span>
          <button type="button" className="btn line" onClick={() => ask.current?.showModal()}>{t('mock.finishSection')}</button></div>
      </header>
      <div className={`split ${p ? 'has' : ''}`}>
        {p && <PassageView key={q.p} p={p} lang={e.lang} exam />}
        <div className="stack">
          <div className="between"><p className="num" style={{ fontWeight: 650 }}>{t('of', { a: run.at + 1, b: items.length })}</p>
            <button type="button" className="btn quiet" aria-pressed={marked} onClick={() => setRun({ ...run, marked: marked ? run.marked.filter((x) => x !== q.id) : [...run.marked, q.id] })}><Icon name="flag" />{marked ? t('mock.marked') : t('mock.mark')}</button></div>
          <QuestionView key={q.id} q={q} lang={e.lang} value={run.answers[q.id]} onChange={(a) => setRun({ ...run, answers: { ...run.answers, [q.id]: a } })} />
          <div className="row"><button type="button" className="btn line" disabled={run.at === 0} onClick={() => go(run.at - 1)}>{t('back')}</button>
            {run.at + 1 < items.length ? <button type="button" className="btn" onClick={() => go(run.at + 1)}>{t('next')}</button> : <button type="button" className="btn" onClick={() => ask.current?.showModal()}>{t('mock.finishSection')}</button>}</div>
        </div>
      </div>
      <nav aria-label={t('questions', { n: items.length })} style={{ display: 'grid', gridTemplateColumns: 'repeat(auto-fill, minmax(2.75rem, 1fr))', gap: '0.4rem', marginTop: '1.5rem' }}>
        {items.map((x, i) => { const has = !isEmpty(run.answers[x.id]); const f = run.marked.includes(x.id); return (
          <button key={x.id} type="button" className="num" aria-current={i === run.at ? 'step' : undefined} aria-label={`${i + 1}${has ? '' : `, ${t('results.noAnswer')}`}${f ? `, ${t('mock.marked')}` : ''}`} onClick={() => go(i)} style={{ position: 'relative', height: '2.75rem', borderRadius: 6, border: `1px solid ${i === run.at ? 'var(--orange)' : 'var(--line-strong)'}`, boxShadow: i === run.at ? '0 0 0 1px var(--orange)' : undefined, background: has ? 'var(--sky-soft)' : 'var(--paper)', fontWeight: 600 }}>{i + 1}{f && <span style={{ position: 'absolute', insetBlockStart: 0, insetInlineEnd: 0, borderBlockStart: '10px solid var(--orange)', borderInlineStart: '10px solid transparent', borderStartEndRadius: 5 }} />}</button>) })}
      </nav>
      <dialog ref={ask} className="sheet" aria-labelledby="fin"><div className="stack"><h2 id="fin">{t('mock.finishAsk')}</h2>{empty > 0 && <p>{t('mock.unanswered', { n: empty })}</p>}
        <div className="row"><button type="button" className="btn" onClick={() => { ask.current?.close(); finish() }}>{t('mock.finishSection')}</button><button type="button" className="btn line" onClick={() => ask.current?.close()}>{t('mock.keep')}</button></div></div></dialog>
    </div>
  )
}
