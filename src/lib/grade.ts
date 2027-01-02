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

/** "Select two answers" of AP Computer Science Principles has four choices. It is worth 1 point, all or nothing. */
const pair = (q: Question) => q.k === 'multi' && q.c.length === 4
/** Points a question is worth. ЕНТ gives 2 points for matching and multiple answers. */
export const maxPoints = (q: Question) => (pair(q) ? 1 : q.k === 'multi' || q.k === 'match' ? 2 : q.k === 'open' ? 0 : 1)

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
      if (pair(q)) return wrong === 0 ? 1 : 0
      return wrong === 0 ? 2 : wrong === 1 ? 1 : 0
    }
    case 'match':
      return Math.round((2 * q.a.filter((v, i) => (a as number[])[i] === v).length) / q.a.length)
    case 'open':
      return 0
  }
}
export const isRight = (q: Question, a: Answer | undefined) => q.k !== 'open' && points(q, a) === maxPoints(q)

/** Approximate conversion of 40 raw points; the official tables differ a little between papers. */
const READING: [number, number][] = [[39, 9], [37, 8.5], [35, 8], [33, 7.5], [30, 7], [27, 6.5], [23, 6], [19, 5.5], [15, 5], [13, 4.5], [10, 4], [8, 3.5], [6, 3], [4, 2.5]]
const LISTENING: [number, number][] = [[39, 9], [37, 8.5], [35, 8], [32, 7.5], [30, 7], [26, 6.5], [23, 6], [18, 5.5], [16, 5], [13, 4.5], [11, 4], [8, 3.5], [6, 3], [4, 2.5]]
const band = (table: [number, number][], raw: number) => table.find(([min]) => raw >= min)?.[1] ?? (raw > 0 ? 1 : 0)
/** Bands for the two parts of IELTS that can be marked by a computer. Topics 1.x are reading, 2.x listening. */
export function ieltsBands(topics: Record<string, [number, number]>) {
  const sum = (u: string) => Object.entries(topics).filter(([k]) => k.startsWith(u)).reduce(([a, b], [, [x, y]]) => [a + x, b + y], [0, 0])
  return ([['2.', LISTENING], ['1.', READING]] as const).map(([u, table]) => ({ unit: Number(u[0]) - 1, of: sum(u)[1], band: band(table, sum(u)[0]) })).filter((x) => x.of === 40)
}
