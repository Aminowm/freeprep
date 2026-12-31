import library from '@/data/library.json'
import { byId, topicName, trackName } from './catalog'
import type { Exam } from './types'

export type Resource = {
  title: string
  url: string
  type: 'official' | 'video' | 'text' | 'practice' | 'tool' | 'info'
  /** Track codes, or course ids when the material fits one course only. */
  for: string[]
  lang: string
  by?: string
  /** Set when only a part of the site is free. */
  part?: 1
}
/** `list` is set for a playlist; `id` is then its first video, or empty when it is not known. */
export type VideoRef = { id: string; list?: string; title: string; by: string; lang: string }

export const resources = library as Resource[]
export const tracksOf = (r: Resource) => [...new Set(r.for.map((f) => byId[f]?.track ?? f))]
const order = { official: 0, practice: 1, video: 2, text: 3, tool: 4, info: 5 }
/** Materials for one course: those made for it first, then those for the whole exam.
    After the official ones, materials in the reader's language come first. */
export const linksFor = (e: Exam, lang = 'en') => {
  const own = resources.filter((r) => r.for.includes(e.id))
  const track = resources.filter((r) => r.for.includes(e.track) && !own.includes(r))
  const rank = (r: Resource) => (r.type === 'official' ? 0 : lang !== 'en' && r.lang === lang ? 1 : 2 + order[r.type])
  const sort = (a: Resource, b: Resource) => rank(a) - rank(b)
  return [...own.sort(sort), ...track.sort(sort)]
}

/** Videos by topic ("2.1"), by unit ("2") and for the whole course ("*"). */
export type VideoMap = Record<string, VideoRef[]>
/** Videos for one topic: the closest ones first, and among them those in the reader's language. */
export const videosFor = (map: VideoMap, e: Exam, topic: string, lang: string): VideoRef[] => {
  const near = [topic, topic.split('.')[0], '*'].map((k) => map[k] ?? [])
  // Kazakh readers usually know Russian. Other languages are left out unless there is nothing else.
  const rank = (v: VideoRef) => (v.lang === lang ? 0 : lang === 'kk' && v.lang === 'ru' ? 1 : v.lang === 'en' || v.lang === e.lang ? 2 : 3)
  const all = near.flatMap((g) => [...g].sort((a, b) => rank(a) - rank(b)))
  const fit = all.filter((v) => rank(v) < 3)
  return (fit.length ? fit : all).slice(0, 5)
}
const word: Record<string, string> = { ru: 'объяснение', ko: 'TOPIK', en: 'explained' }
export const videoSearch = (e: Exam, topic: string) =>
  `https://www.youtube.com/results?search_query=${encodeURIComponent(`${e.track === 'AP' ? e.title : trackName[e.track]} ${topicName(e, topic)} ${word[e.lang] ?? ''}`.trim())}`
