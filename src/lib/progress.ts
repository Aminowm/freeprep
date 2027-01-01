import { byId, topicsOf, type Exams, type TopicRef } from './catalog'
import type { Exam } from './types'
import type { Progress, TopicStat } from './store'

/** 0 nothing yet, 1 started, 2 familiar, 3 confident, 4 mastered. */
export type Level = 0 | 1 | 2 | 3 | 4
export const LEVELS = ['none', 'started', 'familiar', 'confident', 'mastered'] as const

/** Uses the last 12 answers, so an early mistake does not follow the student for ever. */
export function levelOf(s: TopicStat | undefined): Level {
  if (!s || !s.n) return 0
  const right = s.last.reduce<number>((x, y) => x + y, 0) / s.last.length
  if (right >= 0.85 && s.last.length >= 5) return s.mix ? 4 : 3
  if (right >= 0.7 && s.last.length >= 3) return 2
  return 1
}
export const accuracy = (s: TopicStat | undefined) => (s && s.last.length ? s.last.reduce<number>((x, y) => x + y, 0) / s.last.length : null)

export function courseProgress(e: Exam, p: Progress) {
  const topics = topicsOf(e)
  const levels = topics.map((t) => (e.deep ? levelOf(p.stats[e.id]?.[t.id]) : p.read[`${e.id}/${t.id}`] ? 4 : 0) as Level)
  const value = Math.round((levels.reduce<number>((a, b) => a + b, 0) / (4 * topics.length)) * 100)
  return { topics, levels, value, done: levels.filter((l) => l >= 3).length }
}

export type Weak = { exam: Exam; topic: TopicRef; acc: number; n: number }
export function weakTopics(p: Progress, limit = 6, ex: Exams = byId): Weak[] {
  const out: Weak[] = []
  for (const id of p.courses) {
    const e = ex[id]
    if (!e?.deep) continue
    for (const t of topicsOf(e)) {
      const s = p.stats[id]?.[t.id]
      const acc = accuracy(s)
      if (s && acc !== null && s.last.length >= 2 && acc < 0.75) out.push({ exam: e, topic: t, acc, n: s.n })
    }
  }
  return out.sort((a, b) => a.acc - b.acc || b.n - a.n).slice(0, limit)
}

export type NextStep = { exam: Exam; topic: TopicRef; why: 'weak' | 'new' | 'review' }
/** One suggestion per course: fix a weak topic first, then move to a new one. */
export function nextStep(e: Exam, p: Progress): NextStep | null {
  const { topics, levels } = courseProgress(e, p)
  const i = topics.findIndex((t, k) => levels[k] === 1 && (p.stats[e.id]?.[t.id]?.last.length ?? 0) >= 3)
  if (i >= 0) return { exam: e, topic: topics[i], why: 'weak' }
  const j = levels.findIndex((l) => l < 2)
  if (j >= 0) return { exam: e, topic: topics[j], why: 'new' }
  const k = levels.findIndex((l) => l < 4)
  return k >= 0 ? { exam: e, topic: topics[k], why: 'review' } : null
}

export const daysLeft = (iso?: string) => {
  if (!iso) return null
  const d = new Date(`${iso}T00:00:00`)
  const now = new Date()
  now.setHours(0, 0, 0, 0)
  const n = Math.round((d.getTime() - now.getTime()) / 864e5)
  return Number.isFinite(n) && n >= 0 ? n : null
}

export function weekCount(p: Progress) {
  const out: { key: string; n: number; date: Date }[] = []
  const now = new Date()
  const monday = new Date(now.getFullYear(), now.getMonth(), now.getDate() - ((now.getDay() + 6) % 7))
  for (let i = 0; i < 7; i++) {
    const d = new Date(monday.getFullYear(), monday.getMonth(), monday.getDate() + i)
    const key = `${d.getFullYear()}-${String(d.getMonth() + 1).padStart(2, '0')}-${String(d.getDate()).padStart(2, '0')}`
    out.push({ key, n: p.days[key] ?? 0, date: d })
  }
  return { days: out, total: out.reduce((a, b) => a + b.n, 0) }
}
