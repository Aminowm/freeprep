'use client'
import { useEffect, useState } from 'react'
import type { Lang } from '@/i18n'
import { useStore } from './store'
import { tidy } from './tidy'
import { useUi } from './ui'

export type AiMode = 'chat' | 'question' | 'review' | 'career'
export type Msg = { role: 'user' | 'assistant'; content: string }
type Known = { on: boolean; adult: boolean }
let known: Promise<Known> | null = null
const check = () => (known ??= fetch('/api/advisor').then((r) => r.json()).then((x) => ({ on: Boolean(x.on), adult: Boolean(x.adult) }), () => { known = null; return { on: false, adult: false } }))

/** null while it is not known yet, 'ask' when the AI is only for people aged 18 and over and this person has not said so. The student can also switch the AI off in the settings. */
export function useAi() {
  const allowed = useUi((s) => s.ai)
  const adult = useUi((s) => s.adult)
  const grade = useStore((s) => s.profile?.grade)
  const [now, set] = useState<Known | null>(null)
  useEffect(() => { void check().then(set) }, [])
  if (!allowed) return false
  if (!now || now.on) return now && now.on
  // Grades 7 to 10 are under 18 for sure.
  return now.adult && !(grade && grade < 11) ? adult || 'ask' : false
}
export class AiError extends Error { constructor(public kind: 'limit' | 'error', public minutes = 0) { super(kind) } }

/** Streams an answer. `onText` gets the whole text so far. */
export async function askAi(body: { mode: AiMode; lang: Lang; data: string; messages?: Msg[] }, onText: (text: string) => void) {
  const r = await fetch('/api/advisor', { method: 'POST', headers: { 'content-type': 'application/json' }, body: JSON.stringify({ ...body, adult: useUi.getState().adult }) }).catch(() => null)
  if (r?.status === 429) throw new AiError('limit', Math.max(1, Math.ceil(Number(r.headers.get('retry-after') ?? 60) / 60)))
  if (r?.status === 503) known = Promise.resolve({ on: false, adult: false }) // not connected: later pages do not offer the AI
  if (!r?.ok || !r.body) throw new AiError('error')
  const reader = r.body.pipeThrough(new TextDecoderStream()).getReader()
  let out = ''
  try { for (;;) { const { done, value } = await reader.read(); if (done) break; out += value; onText(tidy(out)) } } catch { if (!out) throw new AiError('error') }
  if (!out.trim()) throw new AiError('error')
  return tidy(out)
}
