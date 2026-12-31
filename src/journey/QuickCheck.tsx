'use client'
import { useEffect, useMemo, useState } from 'react'
import { useT } from '@/components/I18n'
import { QuestionView, Verdict } from '@/components/Question'
import { byId } from '@/lib/catalog'
import { isEmpty, isRight } from '@/lib/grade'
import { useStore } from '@/lib/store'
import type { Answer, CourseData, Question } from '@/lib/types'
import { getJson, shuffle } from '@/lib/useCourse'

const TOTAL = 6
type Item = { course: string; q: Question }

/** Six short questions, shared between the chosen courses. Answers go into progress like any practice. */
export function QuickCheck({ near, onNext }: { near: boolean; onNext: () => void }) {
  const { t } = useT()
  const courses = useStore((s) => s.courses)
  const answer = useStore((s) => s.answer)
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
    Promise.all(deep.map((c) => getJson<CourseData>(`/data/q/${c}.json`).then((d) => ({ c, d })))).then((all) => {
      if (!on) return
      const pools = all.map(({ c, d }) => shuffle(d.items.filter((q) => !q.m && !q.p && q.d < 3 && (q.k === 'mc' || q.k === 'num') && q.s.length < 420)).map((q) => ({ course: c, q })))
      const out: Item[] = []
      const topics = new Set<string>()
      for (let k = 0; out.length < TOTAL && k < 200; k++) {
        const pool = pools[k % pools.length]
        const at = pool.findIndex((x) => !topics.has(x.course + x.q.t))
        const [x] = pool.splice(Math.max(0, at), 1)
        if (x) { topics.add(x.course + x.q.t); out.push(x) }
      }
      setItems(out)
    }, () => on && setItems([]))
    return () => { on = false }
  }, [near, deep, begun])

  const skip = <button type="button" className="btn line" onClick={onNext}>{t('next')}</button>
  if (!deep.length || items?.length === 0) return <><p className="muted">{t('home.s4none')}</p><div><button type="button" className="btn go" onClick={onNext}>{t('next')}</button></div></>
  if (!items) return <><p className="muted">{t('home.s4text')}</p><p className="muted" role="status">{t('loading')}</p></>
  if (i >= items.length) return <><p role="status">{t('home.s4done', { n: right, m: items.length })}</p><div><button type="button" className="btn go" onClick={onNext}>{t('next')}</button></div></>
  const { course, q } = items[i]
  const e = byId[course]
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
