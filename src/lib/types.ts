export type Exam = {
  id: string
  track: string
  short: string
  title: string
  glyph: string
  lang: string
  scale: [number, number, number]
  units: { name: string; topics: string[] }[]
  minutes?: number
  questions?: number
  /** Own questions, notes and a timed mock exist on this site. */
  deep?: boolean
  /** Practice questions per topic, mock questions excluded. */
  bank?: Record<string, number>
  mock?: { title: string; minutes: number; n: number }[]
}

type Base = {
  id: string
  /** Topic id, "unit.topic". */
  t: string
  /** Difficulty 1 to 3. */
  d: 1 | 2 | 3
  s: string
  e: string
  /** Explanation in Russian, only where the course needs both. */
  er?: string
  p?: string
  /** 1 if the question belongs to a mock. */
  m?: 1
}
export type Question =
  | (Base & { k: 'mc'; c: string[]; a: number })
  | (Base & { k: 'num' | 'text'; a: string[] })
  | (Base & { k: 'multi'; c: string[]; a: number[] })
  | (Base & { k: 'match'; l: string[]; c: string[]; a: number[] })
  | (Base & { k: 'open'; a: string[] })

export type Passage = { title: string; text: string; audio?: [string, string][] }
export type CourseData = {
  items: Question[]
  passages: Record<string, Passage>
  mock: { title: string; minutes: number; ids: string[] }[]
}

/** mc: index, num/text: string, multi: indexes, match: index per row, open: checked points. */
export type Answer = number | string | number[] | null
