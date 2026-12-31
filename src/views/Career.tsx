'use client'
import { useEffect, useRef, useState } from 'react'
import { L, useT } from '@/components/I18n'
import { Head, LoadState } from '@/components/Shell'
import { Stamp } from '@/components/Stamp'
import { byId } from '@/lib/catalog'
import { useStore } from '@/lib/store'
import { useJson } from '@/lib/useCourse'

type Data = { pairs: [string, string, string][]; tasks: [string, string][]; poles: Record<string, [string, string]>; interests: Record<string, string>; jobs: [string, string, string[], string][] }
const AXES = ['EI', 'SN', 'TF', 'JP'] as const
const SIX = ['R', 'I', 'A', 'S', 'E', 'C'] as const

export function Career() {
  const { t, lang } = useT()
  const { career, setCareer, hydrated } = useStore()
  const { data, error, retry } = useJson<Data>(`/data/career/${lang}.json`)
  const [step, setStep] = useState<number | null>(null)
  const [a, setA] = useState<Record<number, number>>({})
  const top = useRef<HTMLHeadingElement>(null)
  useEffect(() => { if (step !== null) top.current?.focus() }, [step])
  if (!data || !hydrated) return <><Head title={t('career.title')} lead={t('career.lead')} /><LoadState error={error} retry={retry} /></>
  if (step === null && career) return <Result data={data} again={() => { setA({}); setStep(0) }} />
  if (step === null) return (
    <><Head title={t('career.title')} lead={t('career.lead')} /><p style={{ maxWidth: '62ch' }}>{t('career.note')}</p><p style={{ marginTop: '1.5rem' }}><button type="button" className="btn go big" onClick={() => setStep(0)}>{t('start')}</button></p></>
  )
  // Five short screens: four with five pairs each, then the 24 activities in three parts.
  const n = data.pairs.length
  const screens = [0, 1, 2, 3].map((i) => ({ kind: 1, from: i * 5, to: i * 5 + 5 })).concat([0, 1, 2].map((i) => ({ kind: 2, from: n + i * 8, to: n + i * 8 + 8 })))
  const s = screens[step]
  const idx = Array.from({ length: s.to - s.from }, (_, i) => s.from + i)
  const full = idx.every((i) => a[i] !== undefined)
  const finish = () => {
    // Each scale ends up between -100 (left pole) and 100 (right pole).
    const axes = AXES.map((x) => { const v = data.pairs.flatMap((p, i) => (p[0] === x ? [a[i]] : [])); return Math.round((v.reduce((p, q) => p + q, 0) / (v.length * 2)) * 100) }) as [number, number, number, number]
    const interests = SIX.map((x) => { const v = data.tasks.flatMap((p, i) => (p[0] === x ? [a[n + i]] : [])); return Math.round((v.reduce((p, q) => p + q, 0) / (v.length * 2)) * 100) })
    setCareer({ at: Date.now(), axes, interests })
    setStep(null)
    window.scrollTo({ top: 0 })
  }
  return (
    <div className="stack" style={{ gap: '1.25rem' }}>
      <div className="bar" aria-hidden="true"><i style={{ width: `${(100 * step) / screens.length}%` }} /></div>
      <div className="between"><h1 ref={top} tabIndex={-1} style={{ outline: 'none', fontSize: 'clamp(1.7rem, 4vw, 2.4rem)' }}>{t(s.kind === 1 ? 'career.part1' : 'career.part2')}</h1><p className="num muted">{t('of', { a: step + 1, b: screens.length })}</p></div>
      <ul className="list">{idx.map((i) => s.kind === 1 ? <Pair key={i} p={data.pairs[i]} value={a[i]} set={(v) => setA({ ...a, [i]: v })} /> : (
        <li key={i}><fieldset className="item" style={{ gridTemplateColumns: 'repeat(auto-fit, minmax(min(100%, 17rem), 1fr))', paddingBlock: '0.9rem' }}><legend className="vh">{data.tasks[i - n][1]}</legend><span aria-hidden="true">{data.tasks[i - n][1]}</span>
          <span className="chips" role="radiogroup" aria-label={data.tasks[i - n][1]}>{([[0, 'career.no'], [1, 'career.maybe'], [2, 'career.yes']] as const).map(([v, k]) => <button key={v} type="button" role="radio" aria-checked={a[i] === v} className="chip" onClick={() => setA({ ...a, [i]: v })}>{t(k)}</button>)}</span></fieldset></li>))}</ul>
      <div className="row"><button type="button" className="btn line" onClick={() => setStep(step ? step - 1 : null)}>{t('back')}</button>
        <button type="button" className="btn" disabled={!full} onClick={() => { if (step + 1 < screens.length) { setStep(step + 1); window.scrollTo({ top: 0 }) } else finish() }}>{t(step + 1 < screens.length ? 'next' : 'q.finish')}</button></div>
    </div>
  )
}

function Pair({ p, value, set }: { p: [string, string, string]; value?: number; set: (v: number) => void }) {
  const { t } = useT()
  const names = [p[1], t('career.closer'), t('career.middle'), t('career.closerR'), p[2]]
  return (
    <li style={{ paddingBlock: '1rem' }}>
      <div className="pair" role="radiogroup" aria-label={`${p[1]} / ${p[2]}`}>
        <span aria-hidden="true">{p[1]}</span>
        <span className="dots">{[-2, -1, 0, 1, 2].map((v, i) => <button key={v} type="button" role="radio" aria-checked={value === v} aria-label={names[i]} title={names[i]} onClick={() => set(v)} style={{ ['--s' as string]: `${1.15 + Math.abs(v) * 0.35}rem` }}><i /></button>)}</span>
        <span aria-hidden="true">{p[2]}</span>
      </div>
    </li>
  )
}

function Result({ data, again }: { data: Data; again: () => void }) {
  const { t, date } = useT()
  const career = useStore((s) => s.career)!
  const code = AXES.map((x, i) => (career.axes[i] > 0 ? x[1] : x[0])).join('')
  const top = SIX.map((k, i) => ({ k, v: career.interests[i] })).sort((x, y) => y.v - x.v)
  // Interests decide; matching preferences only break near ties.
  const score = ([c, poles]: Data['jobs'][number]) => [...c].reduce((sum, k, i) => sum + career.interests[SIX.indexOf(k as 'R')] * [3, 2, 1][i], 0) / 6 + [...poles].filter((p) => code.includes(p)).length * 3
  const jobs = [...data.jobs].sort((x, y) => score(y) - score(x)).slice(0, 8)
  const exams = [...new Set(jobs.slice(0, 5).flatMap((j) => j[2]))].filter((x) => byId[x]).slice(0, 8)
  return (
    <>
      <Head title={t('career.result')} lead={date(career.at)} />
      <section aria-labelledby="int"><h2 id="int" style={{ marginBottom: '0.75rem' }}>{t('career.interests')}</h2>
        <ul className="stack" style={{ gap: '0.7rem', maxWidth: '44rem' }}>{top.map(({ k, v }) => <li key={k} style={{ display: 'grid', gridTemplateColumns: 'minmax(8rem, 14rem) 1fr 2.5rem', gap: '1rem', alignItems: 'center' }}><span>{data.interests[k]}</span><span className="bar"><i style={{ width: `${v}%` }} /></span><span className="num" style={{ textAlign: 'end' }}>{v}</span></li>)}</ul></section>
      <section className="sect" aria-labelledby="jobs"><div><h2 id="jobs">{t('career.jobs')}</h2><p className="muted" style={{ marginTop: '0.35rem' }}>{t('career.jobsText')}</p></div>
        <ol style={{ display: 'grid', gridTemplateColumns: 'repeat(auto-fit, minmax(min(100%, 17rem), 1fr))', columnGap: '2.5rem' }}>{jobs.map((j) => <li key={j[3]} className="item" style={{ borderTop: '1px solid var(--line)' }}><b>{j[3]}</b><span className="small muted">{[...j[0]].slice(0, 2).map((k) => data.interests[k]).join(', ')}</span></li>)}</ol></section>
      <section className="sect" aria-labelledby="ex"><h2 id="ex">{t('career.subjects')}</h2>
        <ul className="row" style={{ gap: '1rem' }}>{exams.map((x) => <li key={x}><L href={`/course/${x}`} aria-label={byId[x].title}><Stamp exam={byId[x]} width="6.2rem" /></L></li>)}</ul></section>
      <section className="sect" aria-labelledby="ty"><h2 id="ty">{t('career.type', { code })}</h2>
        <ul className="stack" style={{ gap: '1.4rem', maxWidth: '44rem' }}>{AXES.map((x, i) => {
          const v = career.axes[i], pole = v > 0 ? x[1] : x[0]
          return <li key={x}><div className="between"><span style={{ fontWeight: v <= 0 ? 700 : 400 }}>{data.poles[x[0]][0]}</span><span style={{ fontWeight: v > 0 ? 700 : 400 }}>{data.poles[x[1]][0]}</span></div>
            <div aria-hidden="true" style={{ position: 'relative', height: 12, marginBlock: '0.4rem', borderRadius: 6, background: 'var(--sunk)' }}><i style={{ position: 'absolute', insetInlineStart: '50%', top: 0, bottom: 0, width: 1, background: 'var(--line-strong)' }} /><i style={{ position: 'absolute', insetInlineStart: `calc(${50 + v / 2}% - 8px)`, top: -2, width: 16, height: 16, borderRadius: 8, background: 'var(--series)', border: '2px solid var(--bg)' }} /></div>
            <p className="muted">{data.poles[pole][1]}</p></li>
        })}</ul></section>
      <section className="sect"><p className="aside" style={{ maxWidth: '68ch' }}>{t('career.note')} {t('career.about')}</p><div><button type="button" className="btn line" onClick={again}>{t('career.again')}</button></div></section>
    </>
  )
}
