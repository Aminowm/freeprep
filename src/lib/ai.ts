'use client'
import { useEffect, useState } from 'react'
import type { Lang } from '@/i18n'
import { useUi } from './ui'

export type AiMode = 'chat' | 'question' | 'review' | 'career'
export type Msg = { role: 'user' | 'assistant'; content: string }
let known: Promise<boolean> | null = null
const check = () => (known ??= fetch('/api/advisor').then((r) => r.json()).then((x) => Boolean(x.on), () => { known = null; return false }))

/** null while it is not known yet. The student can also switch the AI off in the settings. */
export function useAi() {
  const allowed = useUi((s) => s.ai)
  const [on, set] = useState<boolean | null>(null)
  useEffect(() => { void check().then(set) }, [])
  return allowed ? on : false
}
export class AiError extends Error { constructor(public kind: 'limit' | 'error', public minutes = 0) { super(kind) } }

/** Streams an answer. `onText` gets the whole text so far. */
export async function askAi(body: { mode: AiMode; lang: Lang; data: string; messages?: Msg[] }, onText: (text: string) => void) {
  const r = await fetch('/api/advisor', { method: 'POST', headers: { 'content-type': 'application/json' }, body: JSON.stringify(body) }).catch(() => null)
  if (r?.status === 429) throw new AiError('limit', Math.max(1, Math.ceil(Number(r.headers.get('retry-after') ?? 60) / 60)))
  if (r?.status === 503) known = Promise.resolve(false) // not connected: later pages do not offer the AI
  if (!r?.ok || !r.body) throw new AiError('error')
  const reader = r.body.pipeThrough(new TextDecoderStream()).getReader()
  let out = ''
  try { for (;;) { const { done, value } = await reader.read(); if (done) break; out += value; onText(out) } } catch { if (!out) throw new AiError('error') }
  if (!out.trim()) throw new AiError('error')
  return out
}
