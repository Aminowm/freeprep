import library from '@/data/library.json'
import videos from '@/data/videos.json'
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
export type VideoRef = { id: string; title: string; by: string; lang: string }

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

const map = videos as unknown as Record<string, Record<string, VideoRef>>
/** Video for the topic, or the one for the whole unit. */
export const videoFor = (id: string, topic: string): VideoRef | undefined => map[id]?.[topic] ?? map[id]?.[topic.split('.')[0]]
const word: Record<string, string> = { ru: 'объяснение', ko: 'TOPIK', en: 'explained' }
export const videoSearch = (e: Exam, topic: string) =>
  `https://www.youtube.com/results?search_query=${encodeURIComponent(`${e.track === 'AP' ? e.title : trackName[e.track]} ${topicName(e, topic)} ${word[e.lang] ?? ''}`.trim())}`
