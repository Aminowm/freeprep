import type { Answer, Question } from './types'

const norm = (s: string) =>
  s.trim().toLowerCase().replace(/[’']/g, "'").replace(/\s+/g, ' ').replace(/[.!?]+$/, '').replace(/^(the|a|an) /, '')

/** Reads 0,55 / .55 / 11/20 / −3 / 1 1/2 as a number. */
export function toNumber(raw: string): number | null {
  const s = raw.trim().replace(/−/g, '-').replace(',', '.').replace(/\s+/g, ' ')
  let m = /^(-?)(\d+) (\d+)\/(\d+)$/.exec(s)
  if (m) return (m[1] ? -1 : 1) * (Number(m[2]) + Number(m[3]) / Number(m[4]))
  m = /^(-?\d*\.?\d+)\/(\d*\.?\d+)$/.exec(s)
  if (m) return Number(m[2]) ? Number(m[1]) / Number(m[2]) : null
  return /^-?(\d+\.?\d*|\.\d+)$/.test(s) ? Number(s) : null
}

export const isEmpty = (a: Answer | undefined) =>
  a === null || a === undefined || a === '' || (Array.isArray(a) && (a.length === 0 || a.every((v) => v < 0)))

/** Points a question is worth. ЕНТ gives 2 points for matching and multiple answers. */
export const maxPoints = (q: Question) => (q.k === 'multi' || q.k === 'match' ? 2 : q.k === 'open' ? 0 : 1)

export function points(q: Question, a: Answer | undefined): number {
  if (isEmpty(a)) return 0
  switch (q.k) {
    case 'mc':
      return a === q.a ? 1 : 0
    case 'num': {
      const v = toNumber(String(a))
      return v !== null && q.a.some((x) => { const n = toNumber(x); return n !== null && Math.abs(n - v) < 0.006 * Math.max(1, Math.abs(n)) && (Number.isInteger(n) ? n === v : true) }) ? 1 : 0
    }
    case 'text':
      return q.a.some((x) => norm(x) === norm(String(a))) ? 1 : 0
    case 'multi': {
      const got = a as number[]
      const wrong = got.filter((i) => !q.a.includes(i)).length + q.a.filter((i) => !got.includes(i)).length
      return wrong === 0 ? 2 : wrong === 1 ? 1 : 0
    }
    case 'match':
      return Math.round((2 * q.a.filter((v, i) => (a as number[])[i] === v).length) / q.a.length)
    case 'open':
      return 0
  }
}
export const isRight = (q: Question, a: Answer | undefined) => q.k !== 'open' && points(q, a) === maxPoints(q)

/** Approximate conversion used for Academic Reading; the official table differs a little between papers. */
export function ieltsBand(raw: number) {
  const table: [number, number][] = [[39, 9], [37, 8.5], [35, 8], [33, 7.5], [30, 7], [27, 6.5], [23, 6], [19, 5.5], [15, 5], [13, 4.5], [10, 4], [8, 3.5], [6, 3], [4, 2.5]]
  return table.find(([min]) => raw >= min)?.[1] ?? (raw > 0 ? 1 : 0)
}
