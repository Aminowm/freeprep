'use client'
import { useRouter } from 'next/navigation'
import { useEffect, useRef, useState } from 'react'
import { announce, checkCode, googleOn, sendCode, signIn, useAccount } from '@/lib/account'
import { useStore } from '@/lib/store'
import { useT } from './I18n'
import { Icon } from './Icons'
import { Tour } from './Tour'

type Step = 'email' | 'code' | 'me' | 'tour' | 'career'
const GRADES = [7, 8, 9, 10, 11, 12, 13]

/** Everything that happens before the flight: address, code, a few words about the student, a short tour, the career test. */
export function Join({ onDone }: { onDone: () => void }) {
  const { t, lang } = useT()
  const router = useRouter()
  const { profile, tour, career, setProfile, endTour } = useStore()
  const { user, checked, mail: canSend } = useAccount()
  const first: Step = profile ? (tour ? 'career' : 'tour') : 'me'
  const [step, setStep] = useState<Step>(!user && (canSend || !checked) ? 'email' : first)
  const [email, setEmail] = useState('')
  const [code, setCode] = useState('')
  const [digits, setDigits] = useState(6)
  const [ok, setOk] = useState(false)
  const [busy, setBusy] = useState(false)
  const [error, setError] = useState('')
  const [again, setAgain] = useState(0)
  const [name, setName] = useState(profile?.name ?? '')
  const [grade, setGrade] = useState<number | undefined>(profile?.grade)
  const trap = useRef<HTMLInputElement>(null)
  const head = useRef<HTMLHeadingElement>(null)
  useEffect(() => { head.current?.focus() }, [step])
  useEffect(() => { if (again <= 0) return; const i = setTimeout(() => setAgain(again - 1), 1000); return () => clearTimeout(i) }, [again])
  // Signed in by Google, or in another tab. A returning student has a profile already and goes straight on.
  useEffect(() => {
    if (!user || (step !== 'email' && step !== 'code')) return
    let tries = 0
    const i = setInterval(() => {
      const s = useStore.getState(), { state } = useAccount.getState()
      if (s.profile) { clearInterval(i); if (s.tour) onDone(); else setStep('tour') }
      else if (state === 'saved' || ++tries > 12) { clearInterval(i); setStep('me') }
    }, 300)
    return () => clearInterval(i)
  }, [user, step, onDone])

  // Codes cannot be sent now: go on without an account.
  if (step === 'email' && checked && !canSend && !user) setStep(first)

  const mail = async () => {
    if (trap.current?.value) return
    setBusy(true); setError('')
    const sent = await sendCode(email.trim(), lang).catch(() => ({ error: 'error', digits: 0 }))
    setBusy(false)
    if (sent.error) return setError(t(sent.error === 'limit' ? 'join.limit' : 'join.noMail'))
    setDigits(sent.digits || 6)
    setAgain(60); setStep('code')
  }
  const verify = async (x: string) => {
    setBusy(true); setError('')
    const bad = await checkCode(email.trim(), x).catch(() => 'bad')
    setBusy(false)
    if (bad) { setCode(''); setError(t('join.badCode')) }
  }
  const title = (text: string) => <h2 ref={head} tabIndex={-1} style={{ outline: 'none' }}>{text}</h2>

  if (step === 'email') return (
    <form className="stack" onSubmit={(e) => { e.preventDefault(); void mail() }}>
      {title(t('join.title'))}<p className="muted">{t('join.text')}</p>
      <label className="field"><span>{t('join.email')}</span><input className="input" type="email" required autoComplete="email" inputMode="email" maxLength={200} value={email} onChange={(e) => setEmail(e.target.value)} placeholder="name@example.com" dir="ltr" /></label>
      <input ref={trap} type="text" name="website" tabIndex={-1} autoComplete="off" aria-hidden="true" className="vh" />
      <label className="tick"><input type="checkbox" required checked={ok} onChange={(e) => setOk(e.target.checked)} /><span>{t('join.agree')}</span></label>
      {error && <p className="toast bad" role="alert">{error}</p>}
      <div className="row"><button className="btn go big" disabled={busy || !ok || !email.includes('@')}><Icon name="mail" />{t(busy ? 'join.sending' : 'join.send')}</button>{googleOn && <button type="button" className="btn line big" disabled={!ok} onClick={() => void signIn(lang)}>{t('acc.google')}</button>}</div>
    </form>
  )
  if (step === 'code') return (
    <form className="stack" onSubmit={(e) => { e.preventDefault(); void verify(code) }}>
      {title(t('join.codeTitle'))}<p className="muted">{t('join.codeText', { email: email.trim() })}</p>
      <label className="field"><span>{t('join.code')}</span><input className="input code num" inputMode="numeric" autoComplete="one-time-code" pattern={`[0-9]{${digits}}`} maxLength={digits} value={code} dir="ltr" onChange={(e) => { const x = e.target.value.replace(/\D/g, ''); setCode(x); if (x.length === digits && !busy) void verify(x) }} /></label>
      {error && <p className="toast bad" role="alert">{error}</p>}
      <div className="row"><button className="btn go big" disabled={busy || code.length < digits}>{t('join.enter')}</button><button type="button" className="btn line" disabled={again > 0 || busy} onClick={() => void mail()}>{again > 0 ? t('join.wait', { n: again }) : t('join.again')}</button><button type="button" className="btn quiet" onClick={() => { setCode(''); setError(''); setStep('email') }}>{t('join.other')}</button></div>
    </form>
  )
  if (step === 'me') return (
    <form className="stack" onSubmit={(e) => { e.preventDefault(); setProfile({ name: name.trim() || undefined, grade }); void announce(lang); setStep('tour') }}>
      {title(t('join.meTitle'))}<p className="muted">{t(user ? 'join.meText' : 'join.meLocal')}</p>
      <label className="field"><span>{t('join.name')}</span><input className="input" maxLength={40} autoComplete="given-name" value={name} onChange={(e) => setName(e.target.value)} /></label>
      <fieldset><legend className="legend" style={{ marginBottom: '0.5rem' }}>{t('join.grade')}</legend><div className="chips num" role="radiogroup" aria-label={t('join.grade')}>{GRADES.map((g) => <button key={g} type="button" role="radio" aria-checked={grade === g} className="chip" onClick={() => setGrade(g)}>{g > 12 ? t('join.gradeDone') : g}</button>)}</div></fieldset>
      <div><button className="btn go big" disabled={!grade}>{t('next')}</button></div>
    </form>
  )
  if (step === 'tour') return <Tour head={head} onDone={() => { endTour(); setStep('career') }} />
  return (
    <div className="stack">
      {title(t('join.careerTitle'))}<p className="muted">{t(career ? 'join.careerDone' : 'join.careerText')}</p>
      <div className="row"><button type="button" className={`btn big ${career ? 'line' : 'go'}`} onClick={() => router.push(`/${lang}/career?start`)}><Icon name="career" />{t(career ? 'join.careerSee' : 'join.careerGo')}</button><button type="button" className={`btn big ${career ? 'go' : 'line'}`} onClick={onDone}>{t('join.careerSkip')}</button></div>
    </div>
  )
}
