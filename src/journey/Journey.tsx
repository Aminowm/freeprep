'use client'
import dynamic from 'next/dynamic'
import { useCallback, useEffect, useMemo, useRef, useState, type ReactNode } from 'react'
import { L, useT } from '@/components/I18n'
import { Icon, Plane } from '@/components/Icons'
import { LangSelect } from '@/components/Shell'
import { Stamp } from '@/components/Stamp'
import { TRACKS, byId, catalog, destinations, trackName } from '@/lib/catalog'
import { stampColor } from '@/lib/colors'
import { nextStep } from '@/lib/progress'
import { useStore } from '@/lib/store'
import type { Key } from '@/i18n'
import { QuickCheck } from './QuickCheck'

const Scene = dynamic(() => import('./Scene'), { ssr: false })
const STOPS = ['letter', 'goal', 'exams', 'courses', 'check', 'arrival'] as const

/** Shown before the 3D part loads, and instead of it on devices without WebGL. */
const BACK = [['#8cc7ef', '#dceffa'], ['#8cc7ef', '#dceffa'], ['#5ba3e4', '#c9e5f8'], ['#4b94de', '#b5daf4'], ['#6d8dc4', '#ffd3ae'], ['#6f83b8', '#ffc79c']]

function hasWebGL() {
  try { const c = document.createElement('canvas'); return Boolean(c.getContext('webgl2')) } catch { return false }
}

export function Journey() {
  const { t, lang, list } = useT()
  const s = useStore()
  const root = useRef<HTMLDivElement>(null)
  const back = useRef<HTMLDivElement>(null)
  const pos = useRef(0)
  const [stop, setStop] = useState(0)
  const [three, setThree] = useState(false)
  const [drawn, setDrawn] = useState(false)
  const [calm, setCalm] = useState(false)
  const flight = useRef(0)
  const [years, setYears] = useState<number[]>([])
  // Admission opens in autumn, so from September the nearest year is the next one.
  useEffect(() => { const d = new Date(), y = d.getFullYear() + (d.getMonth() >= 8 ? 1 : 0); setYears([0, 1, 2, 3, 4].map((i) => y + i)) }, [])
  const onReady = useCallback(() => setDrawn(true), [])

  useEffect(() => {
    const q = matchMedia('(prefers-reduced-motion: reduce)')
    const f = () => setCalm(q.matches)
    f(); q.addEventListener('change', f)
    // The text is readable first; the scene starts when the browser has a free moment.
    const go = () => setThree(hasWebGL())
    const id = 'requestIdleCallback' in window ? requestIdleCallback(go, { timeout: 900 }) : setTimeout(go, 300)
    return () => { q.removeEventListener('change', f); if ('cancelIdleCallback' in window) cancelIdleCallback(id as number); else clearTimeout(id) }
  }, [])

  useEffect(() => {
    const read = () => {
      const vh = innerHeight
      const secs = [...(root.current?.querySelectorAll<HTMLElement>('[data-stop]') ?? [])].map((e) => e.getBoundingClientRect())
      let v = 0
      // A section holds its picture while it fills the screen; the gap between two sections is the flight.
      for (let i = 1; i < secs.length; i++) {
        const gap = secs[i].top - secs[i - 1].bottom
        v += Math.min(1, Math.max(0, (vh * 0.85 - secs[i - 1].bottom) / (vh * 0.7 + gap)))
      }
      pos.current = v
      const n = Math.round(v)
      setStop(n)
      if (back.current) back.current.style.background = `linear-gradient(${BACK[n][0]}, ${BACK[n][1]})`
    }
    read()
    addEventListener('scroll', read, { passive: true }); addEventListener('resize', read)
    return () => { removeEventListener('scroll', read); removeEventListener('resize', read) }
  }, [])

  const fly = useCallback((to: number) => {
    const el = document.getElementById(STOPS[to])
    if (!el) return
    const from = scrollY
    const end = Math.min(document.documentElement.scrollHeight - innerHeight, Math.max(0, el.getBoundingClientRect().top + from))
    const focus = () => el.querySelector<HTMLElement>('h2, h1')?.focus({ preventScroll: true })
    cancelAnimationFrame(flight.current)
    if (calm) { scrollTo(0, end); focus(); return }
    const ms = Math.min(3200, 900 + Math.abs(end - from) * 0.75), t0 = performance.now()
    const stopIt = () => { cancelAnimationFrame(flight.current); off() }
    const off = () => ['wheel', 'touchstart', 'keydown'].forEach((e) => removeEventListener(e, stopIt))
    ;['wheel', 'touchstart', 'keydown'].forEach((e) => addEventListener(e, stopIt, { passive: true }))
    const step = (now: number) => {
      const x = Math.min(1, (now - t0) / ms), k = x < 0.5 ? 4 * x ** 3 : 1 - (-2 * x + 2) ** 3 / 2
      scrollTo({ top: from + (end - from) * k, behavior: 'instant' })
      if (x < 1) flight.current = requestAnimationFrame(step)
      else { off(); focus() }
    }
    flight.current = requestAnimationFrame(step)
  }, [calm])

  const { place, dest, year } = s.goal
  const suggested = destinations.find((d) => d.id === place)?.tracks ?? []
  const tracks = s.goal.tracks ?? []
  const letter = useMemo(() => ({ dear: t('home.dearSir'), ask: t('home.letter'), dest: dest?.trim() ?? '', place: list(place && t(`dest.${place}` as Key), !!year && String(year)) }), [t, list, dest, place, year])
  const gates = useMemo(() => (tracks.length ? tracks : s.courses.map((c) => byId[c]?.track).filter((x, i, a) => x && a.indexOf(x) === i)).map((x) => trackName[x]), [tracks.join(), s.courses.join()]) // eslint-disable-line react-hooks/exhaustive-deps
  const stamps = useMemo(() => s.courses.map((id) => byId[id]).filter(Boolean).map((e) => ({ id: e.id, name: e.short, color: stampColor(e) })), [s.courses])
  const setTrack = (x: string) => s.setGoal({ tracks: tracks.includes(x) ? tracks.filter((y) => y !== x) : [...tracks, x] })
  const steps = s.courses.map((id) => byId[id]).filter(Boolean).map((e) => nextStep(e, s)).filter((x) => x !== null)
  const first = steps.find((x) => x.why === 'weak') ?? steps[0]
  const names: Key[] = ['home.title', 'home.s1', 'home.s2', 'home.s3', 'home.s4', 'home.s5']

  return (
    <div ref={root} className="trip" data-stop-now={stop}>
      <a className="btn skip" href="#main">{t('skip')}</a>
      <div ref={back} className="trip-sky" style={{ background: `linear-gradient(${BACK[0][0]}, ${BACK[0][1]})` }}>
        {three && <div style={{ position: 'absolute', inset: 0, opacity: drawn ? 1 : 0, transition: 'opacity .7s' }}><Scene s={pos} letter={letter} rtl={lang === 'ar'} gates={gates} stamps={stamps} sign={dest?.trim() || (place ? t(`dest.${place}` as Key) : 'University')} calm={calm} onReady={onReady} /></div>}
      </div>
      <header className="trip-top"><L href="/" className="brand"><Plane />FreePrep</L><div className="row" style={{ flexWrap: 'nowrap' }}><LangSelect compact /><L className="btn trip-study" href="/learn">{t('home.toStudy')}</L></div></header>
      <nav className="trip-way" aria-label={t('nav.menu')}>{STOPS.map((x, i) => <a key={x} href={`#${x}`} aria-current={i === stop ? 'step' : undefined} onClick={(e) => { e.preventDefault(); fly(i) }}><span>{t(names[i])}</span></a>)}</nav>
      <main id="main">
        <Stop id="letter" bare>
          <h1 tabIndex={-1}>{t('home.title')}</h1>
          <p className="trip-lead">{t('home.lead')}</p>
          <div className="row" style={{ marginTop: '0.5rem' }}>
            <button type="button" className="btn go big" onClick={() => fly(1)}>{t('start')}</button>
            {s.hydrated && s.courses.length ? <L className="btn line big" href="/learn">{t('home.toStudy')}</L> : <L className="btn line big" href="/courses">{t('home.skipAll')}</L>}
          </div>
        </Stop>

        <Stop id="goal">
          <h2 tabIndex={-1}>{t('home.s1')}</h2><p className="muted">{t('home.s1text')}</p>
          <div className="chips" role="radiogroup" aria-label={t('home.s1')}>{destinations.map((d) => <button key={d.id} type="button" role="radio" aria-checked={place === d.id} className="chip" onClick={() => s.setGoal({ place: d.id, tracks: d.tracks.slice(0, 3) })}>{t(`dest.${d.id}` as Key)}</button>)}</div>
          <label className="field"><span>{t('home.uni')}</span><input className="input" maxLength={40} value={dest ?? ''} placeholder={t('home.uniHint')} autoComplete="off" onChange={(e) => s.setGoal({ dest: e.target.value })} /></label>
          <div><p className="legend" style={{ marginBottom: '0.5rem' }}>{t('home.year')}</p><div className="chips num" style={{ minHeight: '2.75rem' }} role="radiogroup" aria-label={t('home.year')}>{years.map((y) => <button key={y} type="button" role="radio" aria-checked={year === y} className="chip" onClick={() => s.setGoal({ year: y })}>{y}</button>)}</div></div>
          <Go onClick={() => fly(2)}>{t('next')}</Go>
        </Stop>

        <Stop id="exams">
          <h2 tabIndex={-1}>{t('home.s2')}</h2><p className="muted">{t('home.s2text')}</p>
          <div className="chips" role="group" aria-label={t('home.s2')}>{[...TRACKS].sort((a, b) => rank(suggested, a) - rank(suggested, b)).map((x) => <button key={x} type="button" className="chip" aria-pressed={tracks.includes(x)} onClick={() => setTrack(x)}>{tracks.includes(x) && <Icon name="check" />}{trackName[x]}</button>)}</div>
          <Go onClick={() => fly(3)}>{t('next')}</Go>
        </Stop>

        <Stop id="courses">
          <h2 tabIndex={-1}>{t('home.s3')}</h2><p className="muted">{t('home.s3text')}</p>
          <CoursePick tracks={tracks} />
          <Go onClick={() => fly(4)} disabled={!s.courses.length}>{t('next')}</Go>
        </Stop>

        <Stop id="check">
          <h2 tabIndex={-1}>{t('home.s4')}</h2>
          <QuickCheck near={stop >= 3} onNext={() => fly(5)} />
        </Stop>

        <Stop id="arrival">
          <h2 tabIndex={-1}>{t('home.s5')}</h2>
          {first ? <>
            <p className="muted">{t('home.s5text')}</p>
            <div style={{ display: 'grid', gridTemplateColumns: 'auto 1fr', gap: '1.1rem', alignItems: 'center' }}><Stamp exam={first.exam} width="6rem" /><p><span lang={first.exam.lang} style={{ font: '750 1.6rem/1.1 var(--display)' }}>{first.topic.name}</span><br /><span className="muted" lang={first.exam.lang}>{first.exam.title}</span></p></div>
            <div className="row"><L className="btn go big" href={`/course/${first.exam.id}/${first.topic.id}`}>{t('home.begin')}</L><L className="btn line big" href="/learn">{t('home.toStudy')}</L></div>
          </> : <><p className="muted">{t('home.s5none')}</p><Go onClick={() => fly(3)}>{t('learn.choose')}</Go></>}
          <p className="small muted" style={{ borderTop: '1px solid var(--line)', paddingTop: '0.9rem' }}>{t('home.credits')} <L href="/library">{t('nav.library')}</L></p>
        </Stop>
      </main>
    </div>
  )
}
const rank = (list: string[], x: string) => { const i = list.indexOf(x); return i < 0 ? 99 : i }

function Stop({ id, bare, children }: { id: string; bare?: boolean; children: ReactNode }) {
  return <section id={id} data-stop={id} className="trip-stop"><div className={bare ? 'trip-bare' : 'trip-panel'}>{children}</div></section>
}
function Go({ children, ...p }: { children: ReactNode; onClick: () => void; disabled?: boolean }) {
  return <div><button type="button" className="btn go" {...p}>{children}</button></div>
}

function CoursePick({ tracks }: { tracks: string[] }) {
  const { t } = useT()
  const s = useStore()
  const [all, setAll] = useState(false)
  const [full, setFull] = useState(false)
  const list = useMemo(() => {
    const pool = tracks.length ? catalog.filter((e) => tracks.includes(e.track)) : catalog.filter((e) => e.deep)
    return [...pool].sort((a, b) => Number(Boolean(b.deep)) - Number(Boolean(a.deep)) || tracks.indexOf(a.track) - tracks.indexOf(b.track))
  }, [tracks])
  const shown = all ? list : list.slice(0, 12)
  const extra = s.courses.filter((id) => !shown.some((e) => e.id === id)).map((id) => byId[id]).filter(Boolean)
  const toggle = (id: string) => setFull(!s.toggleCourse(id))
  return (
    <>
      <p role="status" style={{ fontWeight: 650, color: full ? 'var(--bad)' : undefined }}>{full ? t('home.s3full') : t('home.s3count', { n: s.courses.length })}</p>
      <ul className="trip-stamps">{[...extra, ...shown].map((e) => {
        const on = s.courses.includes(e.id)
        return <li key={e.id} data-stamp={e.id}><button type="button" aria-pressed={on} aria-label={e.title} title={e.title} onClick={() => toggle(e.id)}><Stamp exam={e} width="100%" />{on && <span className="trip-on"><Icon name="check" /></span>}</button></li>
      })}</ul>
      {list.length > shown.length && <button type="button" className="btn quiet" style={{ justifySelf: 'start' }} onClick={() => setAll(true)}>{t('all')} ({list.length})</button>}
    </>
  )
}
