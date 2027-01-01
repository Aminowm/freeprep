'use client'
import { useMemo, useState } from 'react'
import { isEmpty, isRight } from '@/lib/grade'
import { useStore } from '@/lib/store'
import type { Answer, Question } from '@/lib/types'
import { shuffle, usePool } from '@/lib/useCourse'
import { useT } from './I18n'
import { PassageView, QuestionView, Verdict } from './Question'

/** Two or three short questions of the same kind right after an explanation. All come from the checked bank. */
export function Mini({ course, lang, kk, q, n = 2 }: { course: string; lang: string; kk: boolean; q: Question; n?: number }) {
  const { t } = useT()
  const { data } = usePool(course, q.t, kk)
  const answer = useStore((s) => s.answer)
  const [value, setValue] = useState<Record<string, Answer>>({})
  const [shown, setShown] = useState<string[]>([])
  const set = useMemo(() => {
    if (!data) return []
    const seen = useStore.getState().seen
    // Same kind of task first, then the same topic and level. New ones before old ones.
    const rank = (x: Question) => (x.f && x.f === q.f ? 0 : 4) + (x.d === q.d ? 0 : 1) + (seen[x.id] === undefined ? 0 : 2)
    return shuffle(data.items.filter((x) => x.id !== q.id && x.s !== q.s && x.k !== 'open' && !x.m)).sort((a, b) => rank(a) - rank(b)).slice(0, n)
  }, [data, q, n])
  if (!set.length) return null
  return (
    <section className="mini stack">
      <div><h4>{t('mini.title')}</h4><p className="small muted">{t('mini.text')}</p></div>
      {set.map((x, i) => {
        const done = shown.includes(x.id)
        const p = x.p ? data!.passages[x.p] : undefined
        return (i === 0 || shown.includes(set[i - 1].id)) && (
          <div key={x.id} className="stack">
            {p && x.p !== q.p && <PassageView p={p} lang={lang} />}
            <QuestionView q={x} lang={lang} value={value[x.id]} onChange={(a) => setValue({ ...value, [x.id]: a })} shown={done} />
            {done ? <Verdict q={x} value={value[x.id]} lang={lang} /> : <div><button type="button" className="btn" disabled={isEmpty(value[x.id])} onClick={() => { answer(course, x.t, x.id, isRight(x, value[x.id])); setShown([...shown, x.id]) }}>{t('q.check')}</button></div>}
          </div>
        )
      })}
      {shown.length === set.length && <p className="toast">{t(set.every((x) => isRight(x, value[x.id])) ? 'mini.good' : 'mini.more')}</p>}
    </section>
  )
}
