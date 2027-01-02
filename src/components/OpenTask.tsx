'use client'
import { useEffect, useState } from 'react'
import type { Question } from '@/lib/types'
import { useT } from './I18n'
import { Choice, Rich } from './Rich'

/** Writing and speaking tasks. A person cannot be graded by a formula, so the student compares with a model and a checklist. */
export function OpenTask({ q, lang, onDone, onText, exam }: { q: Question & { k: 'open' }; lang: string; onDone: (share: number) => void; onText?: (text: string) => void; exam?: boolean }) {
  const { t } = useT()
  const [text, setText] = useState('')
  const [model, setModel] = useState(false)
  const [ok, setOk] = useState<number[]>([])
  const code = q.e.includes('```')
  useEffect(() => { try { setText(localStorage.getItem(`draft:${q.id}`) ?? '') } catch { /* private mode */ } }, [q.id])
  const save = (v: string) => { setText(v); onText?.(v); try { localStorage.setItem(`draft:${q.id}`, v) } catch { /* private mode */ } }
  return (
    <div className="stack">
      <label className="field"><span>{t('q.write')}</span><textarea className={`input ${code ? 'mono' : ''}`} lang={lang} rows={code ? 14 : 9} spellCheck={code ? false : undefined} autoCapitalize={code ? 'off' : undefined} value={text} onChange={(e) => save(e.target.value)} /></label>
      <div className="between"><span className="small muted num">{t('q.words', { n: text.trim() ? text.trim().split(/\s+/).length : 0 })}</span>
        {!exam && <button type="button" className="btn line" aria-expanded={model} onClick={() => setModel(true)} disabled={model}>{t('q.model')}</button>}</div>
      {model && <>
        <div className="passage" lang={lang} dir="ltr"><Rich text={q.e} /></div>
        <fieldset className="opts"><legend className="legend" style={{ marginBottom: '0.6rem' }}>{t('q.selfCheck')}</legend>
          {q.a.map((p, i) => <button key={i} type="button" role="checkbox" aria-checked={ok.includes(i)} className="opt sq" lang={lang} onClick={() => setOk(ok.includes(i) ? ok.filter((x) => x !== i) : [...ok, i])}><span className="key" aria-hidden="true">{ok.includes(i) ? '✓' : ''}</span><span><Choice text={p} /></span><span /></button>)}
        </fieldset>
        <button type="button" className="btn" style={{ justifySelf: 'start' }} onClick={() => onDone(ok.length / q.a.length)}>{t('q.saveSelf')}</button>
      </>}
    </div>
  )
}
