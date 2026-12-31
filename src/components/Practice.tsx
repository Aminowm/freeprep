'use client'
import { useEffect, useRef, useState } from 'react'
import type { Answer, CourseData, Question } from '@/lib/types'
import { isEmpty, isRight } from '@/lib/grade'
import { useStore } from '@/lib/store'
import { useT } from './I18n'
import { OpenTask } from './OpenTask'
import { PassageView, QuestionView, Verdict } from './Question'

/** One set of practice questions with an answer check after each. */
export function Practice({ course, lang, data, set, onAgain, again, onFinish }: { course: string; lang: string; data: CourseData; set: Question[]; onAgain?: () => void; again?: string; onFinish?: (right: number) => void }) {
  const { t } = useT()
  const answer = useStore((s) => s.answer)
  const [i, setI] = useState(0)
  const [value, setValue] = useState<Answer>(null)
  const [shown, setShown] = useState(false)
  const [right, setRight] = useState(0)
  const top = useRef<HTMLDivElement>(null)
  const moved = useRef(false)
  useEffect(() => { setI(0); setValue(null); setShown(false); setRight(0) }, [set])
  useEffect(() => { if (moved.current) top.current?.focus({ preventScroll: false }) }, [i])
  const q = set[i]
  const finished = i >= set.length
  useEffect(() => { if (finished && set.length) onFinish?.(right) }, [finished]) // eslint-disable-line react-hooks/exhaustive-deps
  const go = () => { moved.current = true; setValue(null); setShown(false); setI(i + 1) }
  const check = (ok = isRight(q, value)) => { answer(course, q.t, q.id, ok); if (ok) setRight(right + 1); setShown(true) }
  if (finished) return (
    <div className="empty" ref={top} tabIndex={-1}>
      <h2>{t('q.set')}</h2>
      <p>{t('q.setText', { r: right, n: set.length })}</p>
      {onAgain && <button type="button" className="btn" onClick={onAgain}>{again ?? t('q.again')}</button>}
    </div>
  )
  const p = q.p ? data.passages[q.p] : undefined
  return (
    <div className="stack" ref={top} tabIndex={-1} style={{ outline: 'none', scrollMarginTop: '5rem' }}>
      <div className="between"><p className="num" style={{ fontWeight: 650 }}>{t('of', { a: i + 1, b: set.length })}</p><p className="small muted">{t(`q.d${q.d}`)}</p></div>
      <div className="bar" aria-hidden="true"><i style={{ width: `${(100 * (i + (shown ? 1 : 0))) / set.length}%` }} /></div>
      <div className={`split ${p ? 'has' : ''}`}>
        {p && <PassageView p={p} lang={lang} key={q.p} />}
        <div className="stack">
          <QuestionView q={q} lang={lang} value={value} onChange={setValue} shown={shown} />
          {q.k === 'open' && !shown && <OpenTask key={q.id} q={q} lang={lang} onDone={(s) => check(s >= 0.75)} />}
          {shown && q.k !== 'open' && <Verdict q={q} value={value} lang={lang} />}
          {(q.k !== 'open' || shown) && <div className="row">
            {shown ? <button type="button" className="btn" onClick={go} autoFocus>{i + 1 < set.length ? t('q.next') : t('q.finish')}</button> : <button type="button" className="btn" disabled={isEmpty(value)} onClick={() => check()}>{t('q.check')}</button>}
          </div>}
        </div>
      </div>
    </div>
  )
}
