'use client'
import { useSearchParams } from 'next/navigation'
import { useEffect, useMemo, useRef, useState } from 'react'
import { L, useT } from '@/components/I18n'
import { Head } from '@/components/Shell'
import { Icon } from '@/components/Icons'
import { Rich } from '@/components/Rich'
import { analyse, brief, weekPlan } from '@/lib/advice'
import { byId, topicName } from '@/lib/catalog'
import { snapshot, useStore } from '@/lib/store'

export function Advisor() {
  const { t, n } = useT()
  const s = useStore()
  const a = useMemo(() => analyse(s), [s])
  const plan = weekPlan(a)
  return (
    <>
      <Head title={t('adv.title')} lead={t('adv.lead')} />
      {!s.hydrated ? <p className="muted">{t('loading')}</p> : <section aria-labelledby="an" className="stack" style={{ gap: '1.5rem' }}>
        <h2 id="an">{t('adv.analysis')}</h2>
        {!a.enough ? <p className="muted" style={{ maxWidth: '60ch' }}>{t('adv.needData')}</p> : <>
          <dl style={{ display: 'flex', flexWrap: 'wrap', gap: '1rem 3rem' }}>
            <div><dt className="small muted">{t('adv.answered')}</dt><dd style={{ font: '750 2.6rem/1 var(--display)' }}>{n(a.answered)}</dd></div>
            {a.accuracy !== null && <div><dt className="small muted">{t('adv.accuracy')}</dt><dd style={{ font: '750 2.6rem/1 var(--display)' }}>{a.accuracy}%</dd></div>}
          </dl>
          <div style={{ display: 'grid', gridTemplateColumns: 'repeat(auto-fit, minmax(min(100%, 18rem), 1fr))', gap: '1.5rem 3rem' }}>
            {a.weak.length > 0 && <div><h3 style={{ marginBottom: '0.5rem' }}>{t('adv.weak')}</h3><ul className="list">{a.weak.map((w) => <li key={w.exam.id + w.topic.id}><L className="item" style={{ gridTemplateColumns: '1fr auto' }} href={`/course/${w.exam.id}/${w.topic.id}`}><span><span lang={w.exam.lang}>{w.topic.name}</span><br /><span className="small muted">{w.exam.short}</span></span><b className="num">{Math.round(w.acc * 100)}%</b></L></li>)}</ul></div>}
            {a.courses.some((c) => c.strong.length > 0) && <div><h3 style={{ marginBottom: '0.5rem' }}>{t('adv.strong')}</h3><ul className="list">{a.courses.flatMap((c) => c.strong.slice(0, 4).map((x) => <li key={c.e.id + x} className="item"><span lang={c.e.lang}>{x}</span><span className="small muted">{c.e.short}</span></li>))}</ul></div>}
          </div>
        </>}
        {plan.length > 0 && <div><h3 style={{ marginBottom: '0.6rem' }}>{t('adv.plan')}</h3><ol className="stack" style={{ listStyle: 'decimal', paddingInlineStart: '1.4rem', gap: '0.55rem', maxWidth: '68ch' }}>{plan.map((x, i) => {
          const c = byId[x.course]
          return <li key={i}><L style={{ color: 'inherit' }} href={x.topic ? `/course/${x.course}/${x.topic.id}` : `/mock/${x.course}`}>{x.kind === 'weak' ? t('adv.planWeak', { topic: x.topic!.name, n: x.n! }) : x.kind === 'new' ? t('adv.planNew', { topic: x.topic!.name }) : x.kind === 'mock' ? t('adv.planMock', { course: c.title, n: x.n! }) : t('adv.planFirstMock', { course: c.title })}</L></li>
        })}</ol></div>}
        {a.courses.filter((c) => c.days && c.left > 0).map((c) => <p key={c.e.id} className="aside" style={{ maxWidth: '68ch' }}>{t('adv.pace', { course: c.e.title, d: c.days!, n: c.left, k: Math.max(1, Math.ceil(c.left / Math.max(1, c.days! / 7))) })}</p>)}
      </section>}
      <Chat />
    </>
  )
}

type Msg = { role: 'user' | 'assistant'; content: string }
function Chat() {
  const { t, lang } = useT()
  const about = useSearchParams().get('about')
  const [ready, setReady] = useState<boolean | null>(null)
  const [log, setLog] = useState<Msg[]>([])
  const [text, setText] = useState('')
  const [busy, setBusy] = useState(false)
  const [error, setError] = useState('')
  const end = useRef<HTMLDivElement>(null)
  useEffect(() => { fetch('/api/advisor').then((r) => r.json()).then((x) => setReady(Boolean(x.on)), () => setReady(false)) }, [])
  useEffect(() => {
    if (!about) return
    const [c, topic] = about.split('/')
    if (byId[c]) setText(`${byId[c].title}, ${topicName(byId[c], topic)}: `)
  }, [about])
  const send = async (q: string) => {
    if (!q.trim() || busy) return
    const next: Msg[] = [...log, { role: 'user', content: q.trim() }]
    setLog(next); setText(''); setError(''); setBusy(true)
    try {
      const r = await fetch('/api/advisor', { method: 'POST', headers: { 'content-type': 'application/json' }, body: JSON.stringify({ lang, brief: brief(snapshot()), messages: next.slice(-12) }) })
      if (r.status === 429) { setError(t('adv.limit', { n: Math.max(1, Math.ceil(Number(r.headers.get('retry-after') ?? 60) / 60)) })); setLog(log); setText(q); return }
      if (!r.ok || !r.body) throw new Error(String(r.status))
      const reader = r.body.pipeThrough(new TextDecoderStream()).getReader()
      let out = ''
      for (;;) { const { done, value } = await reader.read(); if (done) break; out += value; setLog([...next, { role: 'assistant', content: out }]); end.current?.scrollIntoView({ block: 'nearest' }) }
      if (!out.trim()) throw new Error('empty')
    } catch { setError(t('adv.error')); setLog(log); setText(q) } finally { setBusy(false) }
  }
  return (
    <section className="sect" aria-labelledby="chat">
      <div className="between"><h2 id="chat">{t('adv.chat')}</h2>{log.length > 0 && <button type="button" className="btn quiet" onClick={() => setLog([])}>{t('adv.clear')}</button>}</div>
      {ready === false ? <p className="aside" style={{ maxWidth: '62ch' }}>{t('adv.off')}</p> : <>
        <p className="muted small" style={{ maxWidth: '62ch' }}>{t('adv.chatText')}</p>
        <div className="stack" aria-live="polite" aria-busy={busy}>{log.map((m, i) => m.role === 'user' ? <p key={i} style={{ justifySelf: 'end', maxWidth: '44ch', padding: '0.65rem 1rem', borderRadius: 14, background: 'var(--sky-soft)' }}>{m.content}</p> : <Rich key={i} text={m.content} />)}{busy && log.at(-1)?.role === 'user' && <p className="muted">{t('loading')}</p>}<div ref={end} /></div>
        {error && <p className="toast bad" role="alert">{error}</p>}
        {!log.length && <div className="chips">{(['adv.s1', 'adv.s2', 'adv.s3'] as const).map((k) => <button key={k} type="button" className="chip" disabled={!ready} onClick={() => send(t(k))}>{t(k)}</button>)}</div>}
        <form style={{ display: 'grid', gridTemplateColumns: '1fr auto', gap: '0.6rem', alignItems: 'end' }} onSubmit={(e) => { e.preventDefault(); void send(text) }}>
          <textarea className="input" aria-label={t('adv.chat')} rows={2} maxLength={1500} placeholder={t('adv.placeholder')} value={text} onChange={(e) => setText(e.target.value)} onKeyDown={(e) => { if (e.key === 'Enter' && !e.shiftKey && !e.nativeEvent.isComposing) { e.preventDefault(); void send(text) } }} />
          <button className="btn" disabled={!ready || busy || !text.trim()}><Icon name="send" />{t('adv.send')}</button></form>
      </>}
    </section>
  )
}
