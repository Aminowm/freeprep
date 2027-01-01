import { byId, destinations, dirIdOf } from './catalog'
import type { Progress } from './store'

/** Exams to begin with, and when. It is a plain rule, so the advice works without the AI. */
export type PathItem = { dir: string; why: 'lang' | 'admission' | 'national' | 'subject'; when: 'now' | 'next' | 'later' }

/** One direction for each exam family in the list of countries. */
const DIR: Record<string, string> = { SAT: 'SAT', IELTS: 'ielts', TOPIK: 'topik-1', HSK: 'hsk-4', JLPT: 'jlpt-n2', ENT: 'ENT', CSCA: 'CSCA', DE: 'testdaf', FR: 'delf-b2', IT: 'imat', UK: 'tmua' }
const LANGUAGE = ['IELTS', 'TOPIK', 'HSK', 'JLPT', 'DE', 'FR']

/** Younger: up to grade 9. Middle: 10 and above. Done: finished school. */
export const stage = (grade: number | undefined) => (!grade ? 'middle' : grade <= 9 ? 'younger' : grade > 12 ? 'done' : 'middle')

/** `suggested` are courses that fit the interests, the best fit first. */
export function examPath(p: Pick<Progress, 'goal' | 'profile'>, suggested: string[]): PathItem[] {
  const tracks = destinations.find((d) => d.id === p.goal.place)?.tracks ?? ['IELTS', 'SAT', 'AP']
  const age = stage(p.profile?.grade)
  const out: PathItem[] = []
  const add = (dir: string | undefined, why: PathItem['why']) => { if (dir && !out.some((x) => x.dir === dir) && (byId[dir] || ['SAT', 'ENT', 'CSCA'].includes(dir))) out.push({ dir, why, when: 'now' }) }
  for (const x of tracks) if (LANGUAGE.includes(x)) { add(DIR[x], 'lang'); if (out.length) break }
  for (const x of tracks) if (!LANGUAGE.includes(x) && DIR[x]) add(DIR[x], x === 'ENT' ? 'national' : 'admission')
  // Subject exams: only of the kind this country asks for.
  const kinds = tracks.includes('CSCA') ? ['CSCA'] : tracks.includes('AP') || !p.goal.place ? ['AP'] : []
  for (const c of suggested.filter((x) => kinds.includes(byId[x]?.track)).slice(0, 2)) add(dirIdOf(c), 'subject')
  const list = out.slice(0, 4)
  return list.map((x, i) => ({ ...x, when: age === 'younger' ? (i === 0 ? 'now' : x.why === 'subject' ? 'later' : 'next') : age === 'done' ? 'now' : i < 2 ? 'now' : 'next' }))
}
