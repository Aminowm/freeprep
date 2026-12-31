'use client'
import { create } from 'zustand'
import { persist } from 'zustand/middleware'
import { MAX_COURSES, byId } from './catalog'

export type TopicStat = { n: number; r: number; last: (0 | 1)[]; mix?: 1; at: number }
export type Mock = {
  id: string
  course: string
  at: number
  score: number
  max: number
  secs?: number
  /** Right and total points by topic. Missing for official tests entered by hand. */
  topics?: Record<string, [number, number]>
  answers?: Record<string, unknown>
  official?: string
}
export type Career = { at: number; axes: [number, number, number, number]; interests: number[] }

export type Progress = {
  courses: string[]
  goal: { place?: string; dest?: string; year?: number; tracks?: string[] }
  dates: Record<string, string>
  stats: Record<string, Record<string, TopicStat>>
  /** Last result for each question: 1 right, 0 wrong. */
  seen: Record<string, 0 | 1>
  read: Record<string, 1>
  mocks: Mock[]
  days: Record<string, number>
  weekGoal: number
  career?: Career
  /** Last change, used when merging with the account. */
  at: number
}
export const emptyProgress: Progress = { courses: [], goal: {}, dates: {}, stats: {}, seen: {}, read: {}, mocks: [], days: {}, weekGoal: 60, at: 0 }

type Actions = {
  hydrated: boolean
  toggleCourse: (id: string) => boolean
  swapCourse: (out: string, into: string) => void
  setGoal: (g: Partial<Progress['goal']>) => void
  setDate: (course: string, date: string) => void
  setWeekGoal: (n: number) => void
  answer: (course: string, topic: string, qid: string, right: boolean) => void
  markRead: (course: string, topic: string) => void
  addMock: (m: Mock, results?: { t: string; id: string; right: boolean }[]) => void
  removeMock: (id: string) => void
  setCareer: (c: Career) => void
  replace: (p: Progress) => void
  reset: () => void
}
export type Store = Progress & Actions

export const dayKey = (d = new Date()) => `${d.getFullYear()}-${String(d.getMonth() + 1).padStart(2, '0')}-${String(d.getDate()).padStart(2, '0')}`

function bump(stats: Progress['stats'], course: string, topic: string, right: boolean, mix?: 1) {
  const old = stats[course]?.[topic] ?? { n: 0, r: 0, last: [], at: 0 }
  const next: TopicStat = { n: old.n + 1, r: old.r + (right ? 1 : 0), last: [...old.last, right ? 1 : 0].slice(-12) as (0 | 1)[], at: Date.now() }
  if (old.mix || (mix && right)) next.mix = 1
  return { ...stats, [course]: { ...stats[course], [topic]: next } }
}

export const useStore = create<Store>()(
  persist(
    (set, get) => ({
      ...emptyProgress,
      hydrated: false,
      toggleCourse: (id) => {
        const { courses } = get()
        if (courses.includes(id)) set({ courses: courses.filter((c) => c !== id), at: Date.now() })
        else if (courses.length >= MAX_COURSES) return false
        else set({ courses: [...courses, id], at: Date.now() })
        return true
      },
      swapCourse: (out, into) => set((s) => ({ courses: s.courses.map((c) => (c === out ? into : c)), at: Date.now() })),
      setGoal: (g) => set((s) => ({ goal: { ...s.goal, ...g }, at: Date.now() })),
      setDate: (course, date) => set((s) => ({ dates: { ...s.dates, [course]: date }, at: Date.now() })),
      setWeekGoal: (weekGoal) => set({ weekGoal, at: Date.now() }),
      answer: (course, topic, qid, right) =>
        set((s) => ({
          stats: bump(s.stats, course, topic, right),
          seen: { ...s.seen, [qid]: right ? 1 : 0 },
          days: { ...s.days, [dayKey()]: (s.days[dayKey()] ?? 0) + 1 },
          at: Date.now(),
        })),
      markRead: (course, topic) => set((s) => ({ read: { ...s.read, [`${course}/${topic}`]: 1 }, at: Date.now() })),
      addMock: (m, results = []) =>
        set((s) => {
          let stats = s.stats
          const seen = { ...s.seen }
          for (const r of results) {
            stats = bump(stats, m.course, r.t, r.right, 1)
            seen[r.id] = r.right ? 1 : 0
          }
          return { mocks: [...s.mocks, m], stats, seen, days: { ...s.days, [dayKey()]: (s.days[dayKey()] ?? 0) + results.length }, at: Date.now() }
        }),
      removeMock: (id) => set((s) => ({ mocks: s.mocks.filter((m) => m.id !== id), at: Date.now() })),
      setCareer: (career) => set({ career, at: Date.now() }),
      replace: (p) => set({ ...emptyProgress, ...p }),
      reset: () => set({ ...emptyProgress, at: Date.now() }),
    }),
    {
      name: 'freeprep',
      version: 1,
      skipHydration: true,
      partialize: ({ courses, goal, dates, stats, seen, read, mocks, days, weekGoal, career, at }) => ({ courses, goal, dates, stats, seen, read, mocks, days, weekGoal, career, at }),
      merge: (saved, now) => {
        const p = { ...now, ...(saved as Partial<Progress>) }
        return { ...p, courses: p.courses.filter((c) => byId[c]) }
      },
    },
  ),
)

export function snapshot(): Progress {
  const { courses, goal, dates, stats, seen, read, mocks, days, weekGoal, career, at } = useStore.getState()
  return { courses, goal, dates, stats, seen, read, mocks, days, weekGoal, career, at }
}

/** Joins progress from two devices. Nothing a student has done is lost. */
export function mergeProgress(a: Progress, b: Progress): Progress {
  const [old, fresh] = a.at <= b.at ? [a, b] : [b, a]
  const stats: Progress['stats'] = structuredClone(old.stats)
  for (const c in fresh.stats) for (const t in fresh.stats[c]) if (!stats[c]?.[t] || fresh.stats[c][t].n >= stats[c][t].n) (stats[c] ??= {})[t] = fresh.stats[c][t]
  const days = { ...old.days }
  for (const d in fresh.days) days[d] = Math.max(days[d] ?? 0, fresh.days[d])
  const mocks = [...new Map([...old.mocks, ...fresh.mocks].map((m) => [m.id, m])).values()].sort((x, y) => x.at - y.at)
  return {
    ...old, ...fresh, stats, days, mocks,
    courses: fresh.courses.length ? fresh.courses : old.courses,
    goal: { ...old.goal, ...fresh.goal }, dates: { ...old.dates, ...fresh.dates },
    seen: { ...old.seen, ...fresh.seen }, read: { ...old.read, ...fresh.read }, career: fresh.career ?? old.career,
  }
}
