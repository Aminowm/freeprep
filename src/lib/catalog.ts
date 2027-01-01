import data from '@/data/catalog.json'
import type { Exam } from './types'

export const catalog = data as unknown as Exam[]
export type Exams = Record<string, Exam>
export const byId: Exams = Object.fromEntries(catalog.map((e) => [e.id, e]))
/** The same courses with Kazakh names and questions where the exam has them. */
export const byIdKk: Exams = Object.fromEntries(catalog.map((e) => [e.id, e.kk ? { ...e, ...e.kk, lang: 'kk' } : e]))
export const deepIds = catalog.filter((e) => e.deep).map((e) => e.id)

export const TRACKS = ['SAT', 'ACT', 'AP', 'IELTS', 'TOEFL', 'DET', 'TOPIK', 'CSCA', 'HSK', 'JLPT', 'ENT', 'UK', 'DE', 'FR', 'IT'] as const

/** What people see instead of an internal track code. */
export const trackName: Record<string, string> = {
  SAT: 'SAT', ACT: 'ACT', AP: 'AP', IELTS: 'IELTS', TOEFL: 'TOEFL', DET: 'Duolingo', TOPIK: 'TOPIK', CSCA: 'CSCA',
  HSK: 'HSK', JLPT: 'JLPT', ENT: 'ЕНТ', UK: 'TMUA, ESAT', DE: 'TestDaF', FR: 'DELF', IT: 'IMAT',
}

/** Exams that universities in each country usually ask international applicants for. */
export const destinations: { id: string; tracks: string[] }[] = [
  { id: 'us', tracks: ['SAT', 'AP', 'IELTS'] },
  { id: 'cn', tracks: ['CSCA', 'HSK', 'IELTS'] },
  { id: 'kr', tracks: ['TOPIK', 'IELTS', 'SAT'] },
  { id: 'gb', tracks: ['IELTS', 'AP', 'UK'] },
  { id: 'kz', tracks: ['ENT', 'IELTS', 'SAT'] },
  { id: 'eu', tracks: ['IELTS', 'SAT', 'DE', 'FR', 'IT'] },
  { id: 'jp', tracks: ['JLPT', 'IELTS', 'SAT'] },
  { id: 'ca', tracks: ['IELTS', 'SAT', 'AP'] },
]

export type TopicRef = { id: string; unit: number; name: string; unitName: string }
export function topicsOf(e: Exam): TopicRef[] {
  return e.units.flatMap((u, i) => u.topics.map((name, j) => ({ id: `${i + 1}.${j + 1}`, unit: i, name, unitName: u.name })))
}
export function topicName(e: Exam | undefined, id: string) {
  const [u, t] = id.split('.').map(Number)
  return e?.units[u - 1]?.topics[t - 1] ?? id
}

/** A direction is what a student prepares for: one AP exam, or the whole SAT with both of its sections. */
export type Dir = { id: string; courses: string[]; bundle: boolean }
export const MAX_DIRS = 5
/** Exams made of several subjects. `base` is always taken, `start` is what a new student gets, `order` is the order on the exam day. */
export const BUNDLES: Record<string, { base: string[]; start: string[]; glyph: string; joint?: number }> = {
  SAT: { base: ['sat-rw', 'sat-math'], start: ['sat-rw', 'sat-math'], glyph: 'pencil' },
  ENT: { base: ['ent-history-kz', 'ent-reading', 'ent-mathlit'], start: ['ent-history-kz', 'ent-reading', 'ent-mathlit', 'ent-math', 'ent-physics'], glyph: 'shanyrak', joint: 240 },
  CSCA: { base: [], start: ['csca-math'], glyph: 'hanzi' },
}
export const dirIdOf = (course: string) => { const t = byId[course]?.track; return t && BUNDLES[t] ? t : course }
/** Groups the student's courses into directions. The subjects of a big exam stay in the order of the exam. */
export function dirsOf(courses: string[]): Dir[] {
  const out = new Map<string, string[]>()
  for (const c of courses) if (byId[c]) out.set(dirIdOf(c), [...(out.get(dirIdOf(c)) ?? []), c])
  return [...out].map(([id, list]) => {
    const base = BUNDLES[id]?.base ?? []
    return { id, bundle: Boolean(BUNDLES[id]), courses: [...base.filter((c) => list.includes(c)), ...list.filter((c) => !base.includes(c))] }
  })
}
/** Everything a student can choose, big exams as one item. */
export const allDirs: Dir[] = [...new Set(catalog.map((e) => dirIdOf(e.id)))].map((id) => ({ id, bundle: Boolean(BUNDLES[id]), courses: BUNDLES[id]?.start ?? [id] }))
export const isDir = (id: string) => Boolean(BUNDLES[id] || byId[id])
export const dirTrack = (d: Dir) => (d.bundle ? d.id : byId[d.id].track)
export type Face = Pick<Exam, 'track' | 'glyph' | 'short' | 'title' | 'lang'>
/** Name and picture of a direction. */
export function faceOf(d: Dir, ex: Exams): Face {
  if (!d.bundle) return ex[d.id]
  const kk = ex[d.courses[0]]?.lang === 'kk'
  const name = d.id === 'ENT' && kk ? 'ҰБТ' : trackName[d.id]
  return { track: d.id, glyph: BUNDLES[d.id].glyph, short: name, title: name, lang: d.id === 'ENT' ? (kk ? 'kk' : 'ru') : 'en' }
}
/** Name of a subject inside its direction: "Math" instead of "SAT Math". */
export const inside = (e: Exam) => e.title.replace(/^(SAT|ЕНТ|ҰБТ|CSCA)[:,]? /, '').replace(/ \((профильный предмет|бейіндік пән)\)$/, '')
