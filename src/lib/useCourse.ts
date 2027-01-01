'use client'
import { useCallback, useEffect, useMemo, useState } from 'react'
import { byId, topicsOf } from './catalog'
import type { CourseData, MockData, Question } from './types'

const cache = new Map<string, Promise<unknown>>()
export function getJson<T>(url: string): Promise<T> {
  let p = cache.get(url) as Promise<T> | undefined
  if (!p) {
    p = fetch(url).then((r) => { if (!r.ok) throw new Error(String(r.status)); return r.json() as Promise<T> })
    p.catch(() => cache.delete(url))
    cache.set(url, p)
  }
  return p
}
export function useJson<T>(url: string | null) {
  const [state, set] = useState<{ data?: T; error?: boolean }>({})
  const load = useCallback(() => {
    if (!url) return
    let live = true
    set({})
    getJson<T>(url).then((data) => live && set({ data }), () => live && set({ error: true }))
    return () => { live = false }
  }, [url])
  useEffect(load, [load])
  return { ...state, retry: load }
}
/** Several files at once. The list is compared by its text, so a new array with the same addresses loads nothing. */
export function useAll<T>(urls: string[] | null) {
  const key = urls?.join(' ') ?? ''
  const [state, set] = useState<{ key: string; data?: T[]; error?: boolean }>({ key: '' })
  const load = useCallback(() => {
    if (!key) return
    let live = true
    set({ key })
    Promise.all(key.split(' ').map((u) => getJson<T>(u))).then((data) => live && set({ key, data }), () => live && set({ key, error: true }))
    return () => { live = false }
  }, [key])
  useEffect(load, [load])
  // Until the effect runs, the state still holds the previous list.
  return { data: state.key === key ? state.data : undefined, error: state.key === key ? state.error : undefined, retry: load }
}
export const poolFile = (course: string, topic: string, kk: boolean) => `/data/q/${course}/${topic}${kk && byId[course]?.kk ? '.kk' : ''}.json`
/** Practice questions of one topic, or of the whole course when the topic is empty. */
export function usePool(course: string | null, topic: string, kk: boolean) {
  const e = course ? byId[course] : null
  const urls = e?.deep ? (topic ? [topic] : topicsOf(e).map((t) => t.id)).map((t) => poolFile(e.id, t, kk)) : null
  const { data, error, retry } = useAll<CourseData>(urls)
  const joined = useMemo<CourseData | undefined>(() => data && { items: data.flatMap((d) => d.items), passages: Object.assign({}, ...data.map((d) => d.passages)) }, [data])
  return { data: joined, error, retry }
}
export const useMockFiles = (files: string[] | null) => useAll<MockData>(files)

export const shuffle = <T,>(xs: T[]) => {
  const a = [...xs]
  for (let i = a.length - 1; i > 0; i--) { const j = Math.floor(Math.random() * (i + 1)); [a[i], a[j]] = [a[j], a[i]] }
  return a
}
/** Takes new questions first, then old mistakes, then the rest. Questions on one text stay together. */
export function pickSet(pool: Question[], n: number, seen: Record<string, 0 | 1>) {
  const rank = (q: Question) => (seen[q.id] === undefined ? 0 : seen[q.id] === 0 ? 1 : 2)
  const chosen = shuffle(pool).sort((a, b) => rank(a) - rank(b)).slice(0, n)
  const order = new Map<string, number>()
  chosen.forEach((q, i) => { const k = q.p ?? q.id; if (!order.has(k)) order.set(k, i) })
  const place = new Map(pool.map((q, i) => [q.id, i]))
  return chosen.sort((a, b) => order.get(a.p ?? a.id)! - order.get(b.p ?? b.id)! || place.get(a.id)! - place.get(b.id)!)
}
/** Mock questions stay hidden until the student has taken the mock. */
export const visible = (items: Question[], mockTaken: boolean) => (mockTaken ? items : items.filter((q) => !q.m))
