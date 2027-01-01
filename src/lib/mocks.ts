import { BUNDLES, byId, dirIdOf, dirsOf, type Dir, type Exams } from './catalog'
import type { Mock } from './store'

export type MockPart = { course: string; title: string; minutes: number; n: number }
export type MockDef = {
  /** Course or direction, a dot, and the number: "sat-math.3", "SAT.3". */
  key: string
  n: number
  d: 1 | 2 | 3
  courses: string[]
  /** The whole exam, not one subject of it. */
  full: boolean
  parts: MockPart[]
  minutes: number
  questions: number
  /** All subjects share one timer. */
  joint: boolean
}

function define(key: string, n: number, courses: string[], full: boolean, ex: Exams, joint?: number): MockDef {
  const parts = courses.flatMap((c) => (ex[c].parts ?? []).map((p) => ({ ...p, course: c })))
  return { key, n, d: ex[courses[0]].levels![n - 1], courses, full, parts, minutes: joint ?? parts.reduce((a, p) => a + p.minutes, 0), questions: parts.reduce((a, p) => a + p.n, 0), joint: Boolean(joint) }
}
const count = (c: string) => byId[c]?.levels?.length ?? 0
/** Full exams exist only when every chosen subject has all ten variants. */
const fullOf = (d: Dir) => {
  const need = d.id === 'ENT' ? 5 : d.id === 'SAT' ? 2 : 99
  return d.bundle && d.courses.length === need && d.courses.every((c) => count(c) >= 10) ? 10 : 0
}

/** All mocks of one direction: the full exam first, then single subjects. */
export function mocksOf(d: Dir, ex: Exams): MockDef[] {
  const full = Array.from({ length: fullOf(d) }, (_, i) => define(`${d.id}.${i + 1}`, i + 1, d.courses, true, ex, BUNDLES[d.id].joint))
  return [...full, ...d.courses.flatMap((c) => Array.from({ length: count(c) }, (_, i) => define(`${c}.${i + 1}`, i + 1, [c], !d.bundle, ex)))]
}
/** Finds a mock by its address. A full exam takes the subjects the student has chosen. */
export function mockByKey(key: string, mine: string[], ex: Exams): MockDef | null {
  const at = key.lastIndexOf('.')
  const id = key.slice(0, at), n = Number(key.slice(at + 1))
  if (at < 1 || !Number.isInteger(n) || n < 1) return null
  if (byId[id]) return n <= count(id) ? define(key, n, [id], !BUNDLES[dirIdOf(id)], ex) : null
  const d = dirsOf(mine).find((x) => x.id === id)
  return d && n <= fullOf(d) ? define(key, n, d.courses, true, ex, BUNDLES[id].joint) : null
}
export const mockFiles = (courses: string[], n: number, kk: boolean) => courses.map((c) => `/data/mock/${c}/${n}${kk && byId[c]?.kk ? '.kk' : ''}.json`)

/** A mock that was started and not finished stays in this browser under this name. */
export const runKey = (key: string) => `mock:${key}`
export type MockState = { state: 'new' | 'going' | 'done'; last?: Mock; best?: number }
