import { answerText, keyText } from './answers'
import { byId, dirIdOf, dirsOf, faceOf, topicName, type Exams } from './catalog'
import { accuracy, courseProgress, daysLeft, nextStep, weakTopics } from './progress'
import { percent, resultsOf, type Mock, type Progress } from './store'
import type { Answer, Question } from './types'

/** Facts about the student in plain numbers. The page shows them, and the chat gets the same ones, without a name. */
export function analyse(p: Progress, ex: Exams = byId) {
  let n = 0, r = 0
  for (const c of p.courses) for (const t in p.stats[c] ?? {}) { n += p.stats[c][t].n; r += p.stats[c][t].r }
  const weak = weakTopics(p, 6, ex)
  const courses = p.courses.filter((id) => ex[id]).map((id) => {
    const e = ex[id]
    const cp = courseProgress(e, p)
    const strong = cp.topics.filter((_, i) => cp.levels[i] >= 3).map((t) => t.name)
    const left = cp.levels.filter((l) => l < 3).length
    const days = daysLeft(p.dates[dirIdOf(id)] ?? p.dates[id])
    const mocks = resultsOf(p, id)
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
    if (c.step && !out.some((x) => x.course === c.e.id)) out.push({ kind: 'new', course: c.e.id, topic: c.step.topic })
    if (!c.e.levels) continue
    if (c.sinceMock === null && c.value >= 15) out.push({ kind: 'first', course: c.e.id })
    if (c.sinceMock !== null && c.sinceMock >= 14) out.push({ kind: 'mock', course: c.e.id, n: c.sinceMock })
  }
  return out.slice(0, 7)
}

/** Short text for the chat model: courses, levels, mocks, weak topics. No name, email or free text of the student. */
export function brief(p: Progress, ex: Exams = byId) {
  const a = analyse(p, ex)
  const lines = [
    `School grade: ${p.profile?.grade ? gradeText(p.profile.grade) : 'not set'}. Destination: ${p.goal.place ?? 'not set'}. Start year: ${p.goal.year ?? 'not set'}.`,
    `Directions: ${dirsOf(p.courses).map((d) => faceOf(d, ex).title).join(', ') || 'none yet'}.`,
    `Answered questions: ${a.answered}. Right: ${a.accuracy ?? 'no data'}%.`,
    ...a.courses.map((c) => {
      const stats = Object.entries(p.stats[c.e.id] ?? {}).map(([t, s]) => `${topicName(c.e, t)} ${Math.round((accuracy(s) ?? 0) * 100)}% of ${s.n}`)
      return `Course ${c.e.title}: mastery ${c.value}%, exam ${c.days === null ? 'date not set' : `in ${c.days} days`}, topics not started ${c.untouched}. Mocks: ${c.mocks.slice(-4).map((m) => `${m.score}/${m.max}${m.d ? ` (${LEVEL[m.d]})` : ''}`).join(', ') || 'none'}. Topics: ${stats.slice(0, 24).join('; ') || 'no answers yet'}. Next step on the site: ${c.step?.topic.name ?? 'all done'}.`
    }),
  ]
  if (p.career) lines.push(`Career test: interests R,I,A,S,E,C from 0 to 100 are ${p.career.interests.join(', ')}.`)
  return lines.join('\n').slice(0, 9000)
}
const LEVEL = { 1: 'easy', 2: 'medium', 3: 'hard' }
export const gradeText = (g: number) => (g > 12 ? 'finished school' : String(g))

/** One question with its checked answer, for the explanation in simple words. */
export const describe = (e: { title: string }, topic: string, q: Question, a: Answer | undefined, passage?: string) => [
  `Exam: ${e.title}. Topic: ${topic}.`, passage && `Text:\n${passage.slice(0, 3000)}`, `Question:\n${q.s}`,
  'c' in q && `Choices: ${q.c.map((c, i) => `${String.fromCharCode(65 + i)}) ${c}`).join('; ')}`, q.g && `Graph data: ${JSON.stringify(q.g).slice(0, 900)}`,
  `Verified right answer: ${q.k === 'open' ? q.a.join('; ') : keyText(q)}`, `Explanation of the site: ${q.e}`, `Student's answer: ${answerText(q, a) || 'none'}`,
].filter(Boolean).join('\n').slice(0, 8800)

/** A whole mock in text. */
export function describeMock(m: Mock, ex: Exams, items: { course: string; q: Question; a: Answer | undefined; ok: boolean }[]) {
  const subs = m.subs ?? [{ course: m.course, score: m.score, max: m.max, topics: m.topics ?? {} }]
  const wrong = items.filter((x) => !x.ok && x.q.k !== 'open')
  return [
    `Mock level: ${m.d ? LEVEL[m.d] : 'unknown'}. Score ${m.score} of ${m.max} (${percent(m)}%). Time used: ${Math.round((m.secs ?? 0) / 60)} minutes. Left blank: ${wrong.filter((x) => x.a == null || x.a === '').length}.`,
    ...subs.map((s) => `${ex[s.course].title}: ${s.score}/${s.max}. By topic: ${Object.entries(s.topics).map(([t, [a, b]]) => `${topicName(ex[s.course], t)} ${a}/${b}`).join('; ')}.`),
    `Questions answered wrongly:`,
    ...wrong.slice(0, 22).map(({ course, q, a }) => `- [${topicName(ex[course], q.t)}, level ${q.d}] ${q.s.replace(/\s+/g, ' ').slice(0, 170)} | right: ${keyText(q).slice(0, 60)} | student: ${(answerText(q, a) || 'blank').slice(0, 60)}`),
  ].join('\n').slice(0, 9000)
}
