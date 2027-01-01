'use client'
import { useEffect, useMemo, useState } from 'react'
import { useT } from '@/components/I18n'
import { QuestionView, Verdict } from '@/components/Question'
import { byId, topicsOf } from '@/lib/catalog'
import { useExams } from '@/lib/exams'
import { isEmpty, isRight } from '@/lib/grade'
import { useStore } from '@/lib/store'
import type { Answer, CourseData, Question } from '@/lib/types'
import { getJson, poolFile, shuffle } from '@/lib/useCourse'

const TOTAL = 6
type Item = { course: string; q: Question }

/** Six short questions, shared between the chosen courses. Answers go into progress like any practice. */
export function QuickCheck({ near, onNext }: { near: boolean; onNext: () => void }) {
  const { t } = useT()
  const courses = useStore((s) => s.courses)
  const answer = useStore((s) => s.answer)
  const { ex, kk } = useExams()
  const deep = useMemo(() => courses.filter((c) => byId[c]?.deep), [courses])
  const [items, setItems] = useState<Item[] | null>(null)
  const [i, setI] = useState(0)
  const [value, setValue] = useState<Answer>(null)
  const [shown, setShown] = useState(false)
  const [right, setRight] = useState(0)
  const begun = i > 0 || shown
  useEffect(() => {
    if (!near || begun || !deep.length) return
    let on = true
    // Questions lie in one file per topic, so a few topics of each course are enough.
    const plan: [string, string][] = []
    const topics = deep.map((c) => shuffle(topicsOf(byId[c]).filter((x) => byId[c].bank?.[x.id])).map((x): [string, string] => [c, x.id]))
    for (let k = 0; plan.length < TOTAL + 4 && k < 60; k++) { const x = topics[k % topics.length].shift(); if (x) plan.push(x) }
    Promise.all(plan.map(([c, x]) => getJson<CourseData>(poolFile(c, x, kk)).then((d) => shuffle(d.items.filter((q) => !q.m && !q.p && q.d < 3 && (q.k === 'mc' || q.k === 'num') && q.s.length < 420))[0]))).then((found) => {
      if (on) setItems(found.flatMap((q, k) => (q ? [{ course: plan[k][0], q }] : [])).slice(0, TOTAL))
    }, () => on && setItems([]))
    return () => { on = false }
  }, [near, deep, begun, kk])

  const skip = <button type="button" className="btn line" onClick={onNext}>{t('next')}</button>
  if (!deep.length || items?.length === 0) return <><p className="muted">{t('home.s4none')}</p><div><button type="button" className="btn go" onClick={onNext}>{t('next')}</button></div></>
  if (!items) return <><p className="muted">{t('home.s4text')}</p><p className="muted" role="status">{t('loading')}</p></>
  if (i >= items.length) return <><p role="status">{t('home.s4done', { n: right, m: items.length })}</p><div><button type="button" className="btn go" onClick={onNext}>{t('next')}</button></div></>
  const { course, q } = items[i]
  const e = ex[course]
  const check = () => { const ok = isRight(q, value); answer(course, q.t, q.id, ok); if (ok) setRight(right + 1); setShown(true) }
  return (
    <>
      {i === 0 && !shown && <p className="muted">{t('home.s4text')}</p>}
      <div className="between small"><span className="muted" lang={e.lang}>{e.title}</span><span className="num" style={{ fontWeight: 650 }}>{t('of', { a: i + 1, b: items.length })}</span></div>
      <QuestionView key={q.id} q={q} lang={e.lang} value={value} onChange={setValue} shown={shown} />
      {shown && <Verdict q={q} value={value} lang={e.lang} />}
      <div className="row">{shown ? <button type="button" className="btn" onClick={() => { setI(i + 1); setValue(null); setShown(false) }}>{t(i + 1 < items.length ? 'q.next' : 'q.finish')}</button> : <button type="button" className="btn" disabled={isEmpty(value)} onClick={check}>{t('q.check')}</button>}{!shown && skip}</div>
    </>
  )
}
