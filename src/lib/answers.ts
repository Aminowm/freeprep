import type { Answer, Question } from './types'

/** An answer as people read it. */
export function answerText(q: Question, a: Answer | undefined): string {
  if (a === null || a === undefined || a === '') return ''
  if (q.k === 'mc') return q.c[a as number] ?? ''
  if (q.k === 'multi') return (a as number[]).map((i) => q.c[i]).join('; ')
  if (q.k === 'match') return q.l.map((l, i) => `${l}: ${q.c[(a as number[])[i]] ?? '?'}`).join('; ')
  return String(a)
}
export const keyText = (q: Question) => (q.k === 'mc' || q.k === 'multi' || q.k === 'match' ? answerText(q, q.a) : q.k === 'open' ? '' : q.a[0])
