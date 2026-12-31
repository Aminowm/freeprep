'use client'
import { useEffect, useRef, useState } from 'react'
import { useT } from './I18n'
import { Icon } from './Icons'

/** Reads a dialogue with the voices of the browser. Two speakers get two voices or two pitches. */
export function Audio({ lines, lang, exam }: { lines: [string, string][]; lang: 'en' | 'ko'; exam?: boolean }) {
  const { t } = useT()
  const [voices, setVoices] = useState<SpeechSynthesisVoice[] | null>(null)
  const [on, setOn] = useState(false)
  const [open, setOpen] = useState(false)
  const run = useRef(0)
  useEffect(() => {
    if (!('speechSynthesis' in window)) return setVoices([])
    const read = () => setVoices(speechSynthesis.getVoices().filter((v) => v.lang.toLowerCase().startsWith(lang)))
    read()
    const late = setTimeout(read, 1200)
    speechSynthesis.addEventListener('voiceschanged', read)
    return () => { clearTimeout(late); speechSynthesis.removeEventListener('voiceschanged', read); run.current++; speechSynthesis.cancel() }
  }, [lang])
  const none = voices !== null && voices.length === 0
  const play = () => {
    const id = ++run.current
    speechSynthesis.cancel()
    if (on) return setOn(false)
    setOn(true)
    const v = voices ?? []
    const female = v.find((x) => /female|samantha|zira|jenny|aria|yuna|sunhi|heami|google uk english female/i.test(x.name)) ?? v[0]
    const male = v.find((x) => x !== female && /male|daniel|david|guy|injoon|minsu/i.test(x.name)) ?? v.find((x) => x !== female) ?? female
    lines.forEach(([who, text], i) => {
      const u = new SpeechSynthesisUtterance(text)
      u.lang = lang === 'ko' ? 'ko-KR' : 'en-GB'
      u.voice = who === 'm' ? male : female
      u.pitch = male === female ? (who === 'm' ? 0.75 : 1.15) : 1
      u.rate = lang === 'ko' ? 0.88 : 0.95
      if (i === lines.length - 1) u.onend = () => run.current === id && setOn(false)
      u.onerror = () => run.current === id && setOn(false)
      speechSynthesis.speak(u)
    })
  }
  return (
    <div className="stack" style={{ gap: '0.6rem' }}>
      {!none && <div className="row">
        <button type="button" className="btn" onClick={play}><Icon name={on ? 'stop' : 'play'} />{on ? t('q.stop') : t('q.listen')}</button>
        {!exam && <button type="button" className="btn quiet" aria-expanded={open} onClick={() => setOpen(!open)}>{t('q.transcript')}</button>}
      </div>}
      {none && <p className="small muted">{t('q.noVoice')}</p>}
      {(none || open) && <div className="aside" lang={lang}>{lines.map(([w, x], i) => <p key={i}><b>{lang === 'ko' ? (w === 'm' ? '남자' : '여자') : w === 'm' ? 'Man' : 'Woman'}:</b> {x}</p>)}</div>}
    </div>
  )
}
