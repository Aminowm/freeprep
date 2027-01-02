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
  /** The real exam gives a sheet with formulas, and the site has one too. */
  ref?: boolean
  /** Practice questions per topic, mock questions excluded. */
  bank?: Record<string, number>
  /** Difficulty of each mock. Mock 1 is the first number. */
  levels?: (1 | 2 | 3)[]
  /** Sections of a mock. They are the same in every mock of the course. */
  parts?: { title: string; minutes: number; n: number }[]
  /** The parts from this index on are chosen by the student: index, at least, at most. */
  opt?: [number, number, number]
  /** Kazakh names, for the exam that is taken in Kazakh or Russian. */
  kk?: { short: string; title: string; units: { name: string; topics: string[] }[] }
}

/** A drawing made from numbers: ranges, lines, hollow and solid points, short segments, bars, axis names. */
export type Graph = {
  x: [number, number]
  y: [number, number]
  l?: [number, number][][]
  o?: [number, number][]
  d?: [number, number][]
  s?: [number, number, number, number][]
  b?: [number | string, number][]
  /** Names of lines and points, each next to its place. */
  t?: [number, number, string][]
  xl?: string
  yl?: string
}

/** A robot on a grid: rows of "." and "#", its place and direction (0 up, 1 right, 2 down, 3 left), the gray goal square. */
export type Grid = { m: string[]; r: [number, number, number]; q?: [number, number] }
/** Devices of a network (x 0 to 4, y 0 to 2, name) and the connections between them. */
export type Net = { n: [number, number, string][]; e: [number, number][] }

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
  g?: Graph | Grid | Net
  /** Questions of one family train the same step. */
  f?: string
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
}
export type MockData = { d: 1 | 2 | 3; parts: { title: string; minutes: number; items: Question[] }[]; passages: Record<string, Passage> }

/** mc: index, num/text: string, multi: indexes, match: index per row, open: checked points. */
export type Answer = number | string | number[] | null
