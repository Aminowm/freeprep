import { byId, deepIds } from './catalog'
import { accuracy, courseProgress, daysLeft, nextStep, weakTopics } from './progress'
import type { Progress } from './store'

/** Facts about the student in plain numbers. The page shows them, and the chat gets the same ones, without a name. */
export function analyse(p: Progress) {
  let n = 0, r = 0
  for (const c in p.stats) for (const t in p.stats[c]) { n += p.stats[c][t].n; r += p.stats[c][t].r }
  const weak = weakTopics(p, 6)
  const courses = p.courses.filter((id) => byId[id]).map((id) => {
    const e = byId[id]
    const cp = courseProgress(e, p)
    const strong = cp.topics.filter((_, i) => cp.levels[i] >= 3).map((t) => t.name)
    const left = cp.levels.filter((l) => l < 3).length
    const days = daysLeft(p.dates[id])
    const mocks = p.mocks.filter((m) => m.course === id).sort((a, b) => a.at - b.at)
    const last = mocks.at(-1)
    return { e, value: cp.value, strong, left, days, mocks, step: nextStep(e, p), untouched: cp.topics.filter((_, i) => cp.levels[i] === 0).length, sinceMock: last ? Math.floor((Date.now() - last.at) / 864e5) : null }
  })
  return { answered: n, accuracy: n ? Math.round((100 * r) / n) : null, weak, courses, enough: n >= 10 || p.mocks.length > 0 }
}
export type Analysis = ReturnType<typeof analyse>

export type PlanItem = { kind: 'weak' | 'new' | 'mock' | 'first'; course: string; topic?: { id: string; name: string }; n?: number }
export function weekPlan(a: Analysis): PlanItem[] {
  const out: PlanItem[] = a.weak.slice(0, 3).map((w) => ({ kind: 'weak', course: w.exam.id, topic: w.topic, n: Math.round(w.acc * 100) }))
  for (const c of a.courses) {
    if (c.step && !out.some((x) => x.course === c.e.id && x.topic?.id === c.step!.topic.id)) out.push({ kind: 'new', course: c.e.id, topic: c.step.topic })
    if (!deepIds.includes(c.e.id)) continue
    if (c.sinceMock === null && c.value >= 15) out.push({ kind: 'first', course: c.e.id })
    if (c.sinceMock !== null && c.sinceMock >= 14) out.push({ kind: 'mock', course: c.e.id, n: c.sinceMock })
  }
  return out.slice(0, 7)
}

/** Short text for the chat model: courses, levels, mocks, weak topics. No name, email or free text of the student. */
export function brief(p: Progress) {
  const a = analyse(p)
  const lines = [
    `Destination: ${p.goal.place ?? 'not set'}. Start year: ${p.goal.year ?? 'not set'}.`,
    `Answered questions: ${a.answered}. Right: ${a.accuracy ?? 'no data'}%.`,
    ...a.courses.map((c) => {
      const stats = Object.entries(p.stats[c.e.id] ?? {}).map(([t, s]) => `${byId[c.e.id].units[Number(t.split('.')[0]) - 1]?.topics[Number(t.split('.')[1]) - 1]} ${Math.round((accuracy(s) ?? 0) * 100)}% of ${s.n}`)
      return `Course ${c.e.title}: mastery ${c.value}%, exam ${c.days === null ? 'date not set' : `in ${c.days} days`}, topics not started ${c.untouched}. Mocks: ${c.mocks.slice(-4).map((m) => `${m.score}/${m.max}`).join(', ') || 'none'}. Topics: ${stats.slice(0, 30).join('; ') || 'no answers yet'}. Next step on the site: ${c.step?.topic.name ?? 'all done'}.`
    }),
  ]
  if (p.career) lines.push(`Career test: interests R,I,A,S,E,C from 0 to 100 are ${p.career.interests.join(', ')}.`)
  return lines.join('\n').slice(0, 6000)
}
