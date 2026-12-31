'use client'
import { useCallback, useEffect, useState } from 'react'
import type { CourseData, Question } from './types'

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
export const useCourse = (id: string | null) => useJson<CourseData>(id ? `/data/q/${id}.json` : null)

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
  const num = (q: Question) => Number(q.id.split('-').pop())
  return chosen.sort((a, b) => order.get(a.p ?? a.id)! - order.get(b.p ?? b.id)! || num(a) - num(b))
}
/** Mock questions stay hidden until the student has taken the mock. */
export const visible = (items: Question[], mockTaken: boolean) => (mockTaken ? items : items.filter((q) => !q.m))
