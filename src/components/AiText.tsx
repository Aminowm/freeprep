'use client'
import { useEffect, useRef, useState } from 'react'
import { AiError, askAi, useAi, type AiMode, type Msg } from '@/lib/ai'
import { useUi } from '@/lib/ui'
import { useT } from './I18n'
import { Icon } from './Icons'
import { Rich } from './Rich'

const key = (k: string, lang: string) => `ai:${k}:${lang}`
const load = (k: string) => { try { return JSON.parse(localStorage.getItem(k) ?? '[]') as Msg[] } catch { return [] } }

/** Google allows Gemini only for adults, so the site asks once before the first message. */
export function Adult({ then }: { then?: () => void }) {
  const { t } = useT()
  return <div className="aside stack" style={{ maxWidth: '62ch' }}><p>{t('ai.adult')}</p><div><button type="button" className="btn" onClick={() => { useUi.getState().put({ adult: true }); then?.() }}>{t('ai.adultYes')}</button></div></div>
}

/** One AI explanation with follow-up questions. A finished text stays in this browser, so opening the page again costs nothing. */
export function AiText({ mode, data, label, save }: { mode: AiMode; data: () => string; label: string; save?: string }) {
  const { t, lang } = useT()
  const on = useAi()
  const [log, setLog] = useState<Msg[]>([])
  const [busy, setBusy] = useState(false)
  const [error, setError] = useState('')
  const [asked, setAsked] = useState(false)
  const [text, setText] = useState('')
  const box = useRef<HTMLDivElement>(null)
  useEffect(() => { if (save) setLog(load(key(save, lang))) }, [save, lang])
  const go = async (more?: string) => {
    if (busy) return
    const next: Msg[] = more ? [...log, { role: 'user', content: more }] : []
    setBusy(true); setError(''); setLog(next); setText('')
    try {
      // The first question of these modes is added on the server, so the log starts with an answer.
      const out = await askAi({ mode, lang, data: data(), messages: next }, (x) => setLog([...next, { role: 'assistant', content: x }]))
      const full: Msg[] = [...next, { role: 'assistant', content: out }]
      setLog(full)
      if (save) try { localStorage.setItem(key(save, lang), JSON.stringify(full)) } catch { /* private mode */ }
    } catch (e) {
      setLog(log); setText(more ?? '')
      setError(e instanceof AiError && e.kind === 'limit' ? t('adv.limit', { n: e.minutes }) : t('ai.busy'))
    } finally { setBusy(false) }
  }
  if (on === false && !log.length) return null
  return (
    <div className="ai" ref={box}>
      {!log.length && !busy ? <button type="button" className="btn ask" disabled={!on} onClick={() => (on === 'ask' ? setAsked(true) : void go())}><Icon name="spark" />{label}</button> : <>
        <p className="ai-who"><Icon name="spark" />{t('ai.name')}</p>
        <div className="stack" aria-live="polite" aria-busy={busy}>{log.map((m, i) => (m.role === 'user' ? <p key={i} className="mine">{m.content}</p> : <Rich key={i} text={m.content} />))}{busy && log.at(-1)?.role !== 'assistant' && <p className="muted">{t('ai.thinking')}</p>}</div>
        {!busy && on === true && log.length < 9 && <form className="ai-more" onSubmit={(e) => { e.preventDefault(); if (text.trim()) void go(text.trim()) }}>
          <input className="input" aria-label={t('ai.more')} placeholder={t('ai.more')} maxLength={600} value={text} onChange={(e) => setText(e.target.value)} /><button className="btn icon" disabled={!text.trim()}><Icon name="send" /><span className="vh">{t('adv.send')}</span></button></form>}
      </>}
      {asked && on === 'ask' && <Adult then={() => void go()} />}
      {error && <p className="toast bad" role="alert">{error}</p>}
    </div>
  )
}
