'use client'
import { useId } from 'react'
import type { Answer, Question, Passage } from '@/lib/types'
import { isRight, points } from '@/lib/grade'
import { useT } from './I18n'
import { Rich, inline } from './Rich'
import { Audio } from './Audio'
import { Icon } from './Icons'

const KEYS = 'ABCDEFGHIJ'

export function PassageView({ p, lang, exam }: { p: Passage; lang: string; exam?: boolean }) {
  return (
    <section className="passage stack" lang={lang} dir="ltr">
      {p.title && <h2>{p.title}</h2>}
      {p.audio && <Audio lines={p.audio} lang={lang === 'ko' ? 'ko' : 'en'} exam={exam} />}
      {p.text && <Rich text={p.text} />}
    </section>
  )
}

export function answerText(q: Question, a: Answer | undefined): string {
  if (a === null || a === undefined || a === '') return ''
  if (q.k === 'mc') return q.c[a as number] ?? ''
  if (q.k === 'multi') return (a as number[]).map((i) => q.c[i]).join('; ')
  if (q.k === 'match') return q.l.map((l, i) => `${l}: ${q.c[(a as number[])[i]] ?? '?'}`).join('; ')
  return String(a)
}
export const keyText = (q: Question) => (q.k === 'mc' || q.k === 'multi' || q.k === 'match' ? answerText(q, q.a) : q.k === 'open' ? '' : q.a[0])

export function QuestionView({ q, lang, value, onChange, shown }: { q: Question; lang: string; value: Answer | undefined; onChange: (a: Answer) => void; shown?: boolean }) {
  const { t } = useT()
  const id = useId()
  const stem = <div className="stem" id={id} lang={lang}><Rich text={q.s} /></div>
  if (q.k === 'mc' || q.k === 'multi') {
    const multi = q.k === 'multi'
    const sel = multi ? ((value as number[]) ?? []) : []
    return (
      <div className="q" dir="ltr">
        {stem}
        {multi && <p className="small muted" dir="auto">{t('q.multi')}</p>}
        <div className="opts" role={multi ? 'group' : 'radiogroup'} aria-labelledby={id} lang={lang}>
          {q.c.map((c, i) => {
            const on = multi ? sel.includes(i) : value === i
            const good = multi ? (q.a as number[]).includes(i) : q.a === i
            const cls = shown ? (good ? 'ok' : on ? 'no' : '') : ''
            return (
              <button key={i} type="button" role={multi ? 'checkbox' : 'radio'} aria-checked={on} disabled={shown} className={`opt ${multi ? 'sq' : ''} ${cls}`} onClick={() => onChange(multi ? (on ? sel.filter((x) => x !== i) : [...sel, i].sort((a, b) => a - b)) : i)}>
                <span className="key" aria-hidden="true">{KEYS[i]}</span><span>{inline(c)}</span>
                {shown && (good || on) ? <span><Icon name={good ? 'check' : 'close'} /><span className="vh">{good ? t('q.right') : t('q.wrong')}</span></span> : <span />}
              </button>
            )
          })}
        </div>
      </div>
    )
  }
  if (q.k === 'match') {
    const got = (value as number[]) ?? q.l.map(() => -1)
    return (
      <div className="q" dir="ltr">
        {stem}
        <p className="small muted" dir="auto">{t('q.match')}</p>
        <ul className="stack" lang={lang}>
          {q.l.map((l, i) => (
            <li key={i} className="stack" style={{ gap: '0.5rem' }}>
              <p>{inline(l)}</p>
              <div className="chips" role="radiogroup" aria-label={l.replace(/\$/g, '')}>
                {q.c.map((c, j) => (
                  <button key={j} type="button" role="radio" aria-checked={got[i] === j} disabled={shown} className="chip" onClick={() => onChange(got.map((g, k) => (k === i ? j : g)))}>
                    {inline(c)}{shown && q.a[i] === j && <Icon name="check" />}
                  </button>
                ))}
              </div>
            </li>
          ))}
        </ul>
      </div>
    )
  }
  if (q.k === 'open') return <div className="q" dir="ltr">{stem}</div>
  return (
    <div className="q" dir="ltr">
      {stem}
      <input className="input" style={{ maxWidth: '22rem' }} aria-labelledby={id} lang={lang} dir="ltr" placeholder={t('q.type')} autoComplete="off" autoCapitalize="off" spellCheck={false} inputMode={q.k === 'num' ? 'text' : undefined} disabled={shown} value={(value as string) ?? ''} onChange={(e) => onChange(e.target.value)} />
    </div>
  )
}

export function Verdict({ q, value, lang }: { q: Question; value: Answer | undefined; lang: string }) {
  const { t, lang: ui } = useT()
  const right = isRight(q, value)
  const part = !right && points(q, value) > 0
  const e = q.er && (ui === 'ru' || ui === 'kk') ? q.er : q.e
  return (
    <div className={`verdict ${right ? 'ok' : part ? '' : 'no'}`} role="status">
      <h3>{right ? t('q.right') : part ? t('q.partly') : t('q.wrong')}</h3>
      {!right && q.k !== 'mc' && q.k !== 'multi' && <p lang={lang}>{inline(t('q.answer', { a: keyText(q) }))}</p>}
      <div lang={q.er && e === q.er ? 'ru' : lang === 'ko' ? 'en' : lang}><Rich text={e} /></div>
    </div>
  )
}
