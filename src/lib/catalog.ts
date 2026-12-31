import data from '@/data/catalog.json'
import type { Exam } from './types'

export const catalog = data as unknown as Exam[]
export const byId: Record<string, Exam> = Object.fromEntries(catalog.map((e) => [e.id, e]))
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

export const MAX_COURSES = 5
