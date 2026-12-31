'use client'
import { useState } from 'react'
import { L, useT } from '@/components/I18n'
import { Head } from '@/components/Shell'
import { Stamp } from '@/components/Stamp'
import { Icon } from '@/components/Icons'
import { MAX_COURSES, byId } from '@/lib/catalog'
import { useStore } from '@/lib/store'
import { courseProgress, daysLeft, nextStep, weakTopics, weekCount } from '@/lib/progress'

export function Learn() {
  const { t, n, date } = useT()
  const s = useStore()
  const mine = s.courses.map((id) => byId[id]).filter(Boolean)
  if (!s.hydrated) return <><Head title={t('learn.title')} /><p className="muted">{t('loading')}</p></>
  if (!mine.length) return (
    <>
      <Head title={t('learn.empty')} lead={t('learn.emptyText')} />
      <L className="btn go big" href="/courses">{t('learn.choose')}</L>
    </>
  )
  const steps = mine.map((e) => nextStep(e, s)).filter((x) => x !== null)
  // The soonest exam goes first. After that, the course touched longest ago.
  const last = (id: string) => Math.max(0, ...Object.values(s.stats[id] ?? {}).map((x) => x.at))
  steps.sort((a, b) => (daysLeft(s.dates[a.exam.id]) ?? 9999) - (daysLeft(s.dates[b.exam.id]) ?? 9999) || last(a.exam.id) - last(b.exam.id))
  const [first, ...rest] = steps
  const week = weekCount(s)
  const weak = weakTopics(s, 5)
  return (
    <>
      <Head title={t('learn.title')} />
      {first && (
        <section className="airmail" aria-labelledby="next">
          <div style={{ display: 'grid', gridTemplateColumns: 'minmax(0,1fr) auto', gap: '1.25rem', alignItems: 'start' }}>
            <div className="stack">
              <p className="muted" id="next">{t('learn.next')}</p>
              <h2 lang={first.exam.lang}>{first.topic.name}</h2>
              <p><span lang={first.exam.lang}>{first.exam.title}</span>. {t(`learn.why.${first.why}`)}</p>
              <div className="row"><L className="btn go big" href={`/course/${first.exam.id}/${first.topic.id}`}>{t('continue')}</L></div>
            </div>
            <Stamp exam={first.exam} value={courseProgress(first.exam, s).value} width="clamp(5.5rem, 16vw, 8rem)" />
          </div>
        </section>
      )}
      <section className="sect" aria-labelledby="mine">
        <div className="between"><h2 id="mine">{t('learn.myCourses')}</h2><L className="btn quiet" href="/courses">{t('learn.change')}</L></div>
        <ul style={{ display: 'grid', gridTemplateColumns: 'repeat(auto-fill, minmax(8.6rem, 1fr))', gap: '1.4rem 1rem' }}>
          {mine.map((e) => {
            const p = courseProgress(e, s)
            const d = daysLeft(s.dates[e.id])
            const step = rest.find((x) => x.exam.id === e.id)
            const best = s.mocks.filter((m) => m.course === e.id).at(-1)
            return (
              <li key={e.id} className="stack" style={{ gap: '0.45rem', justifyItems: 'start' }}>
                <L href={`/course/${e.id}`} aria-label={`${e.title}. ${t('learn.mastery', { n: p.value })}`}><Stamp exam={e} value={p.value} mark={best ? String(best.score) : undefined} width="8.2rem" /></L>
                <p className="small muted">{d !== null ? t('learn.day', { n: d }) : t('learn.mastery', { n: p.value })}</p>
                {step && <L className="small" lang={e.lang} href={`/course/${e.id}/${step.topic.id}`}>{step.topic.name}</L>}
              </li>
            )
          })}
          {mine.length < MAX_COURSES && (
            <li><L href="/courses" style={{ display: 'grid', placeItems: 'center', width: '8.2rem', aspectRatio: '5 / 6', border: '2px dashed var(--line-strong)', borderRadius: 4, color: 'var(--muted)', textDecoration: 'none', textAlign: 'center', padding: '0.5rem' }}>{t('learn.freeSlot')}</L></li>
          )}
        </ul>
      </section>
      <div style={{ display: 'grid', gridTemplateColumns: 'repeat(auto-fit, minmax(min(100%, 19rem), 1fr))', gap: '0 3rem' }}>
        <section className="sect" aria-labelledby="week">
          <h2 id="week">{t('learn.week')}</h2>
          <p className="num">{t('learn.weekText', { n: n(week.total), goal: n(s.weekGoal) })}</p>
          <div style={{ display: 'grid', gridTemplateColumns: 'repeat(7, 1fr)', gap: '0.4rem', alignItems: 'end', maxWidth: '22rem' }}>
            {week.days.map((d) => {
              const max = Math.max(10, ...week.days.map((x) => x.n))
              return <div key={d.key} style={{ display: 'grid', gap: '0.25rem', textAlign: 'center' }} title={`${date(d.date, { weekday: 'long' })}: ${d.n}`}>
                <div style={{ height: 64, display: 'grid', alignItems: 'end', borderBottom: '1px solid var(--line-strong)' }}><i style={{ height: d.n ? `${Math.max(6, (100 * d.n) / max)}%` : 0, maxWidth: 24, width: '100%', justifySelf: 'center', background: 'var(--series)', borderRadius: '4px 4px 0 0' }} /></div>
                <span className="small muted" aria-hidden="true">{date(d.date, { weekday: 'narrow' })}</span><span className="vh">{date(d.date, { weekday: 'long' })}: {d.n}</span>
              </div>
            })}
          </div>
          {week.total >= s.weekGoal && <p className="toast">{t('learn.weekDone')}</p>}
          <label className="field" style={{ maxWidth: '12rem' }}><span>{t('learn.weekGoal')}</span>
            <select className="select" value={s.weekGoal} onChange={(e) => s.setWeekGoal(Number(e.target.value))}>{[20, 40, 60, 100, 150, 200, 300].map((x) => <option key={x}>{x}</option>)}</select></label>
        </section>
        <section className="sect" aria-labelledby="weak">
          <h2 id="weak">{t('learn.weak')}</h2>
          {weak.length ? <ul className="list">{weak.map((w) => (
            <li key={w.exam.id + w.topic.id}><L className="item" style={{ gridTemplateColumns: '1fr auto' }} href={`/course/${w.exam.id}/${w.topic.id}`}><span><span lang={w.exam.lang} style={{ fontWeight: 600 }}>{w.topic.name}</span><br /><span className="small muted">{w.exam.short}</span></span><span className="num">{Math.round(w.acc * 100)}%</span></L></li>
          ))}</ul> : <p className="muted">{t('learn.weakNone')}</p>}
        </section>
      </div>
      <Dates />
    </>
  )
}

function Dates() {
  const { t } = useT()
  const { courses, dates, setDate } = useStore()
  const [open, setOpen] = useState(false)
  return (
    <section className="sect" aria-labelledby="days">
      <div className="between"><h2 id="days">{t('learn.days')}</h2><button type="button" className="btn quiet" aria-expanded={open} onClick={() => setOpen(!open)}>{t('learn.setDate')}</button></div>
      <ul className="list">{courses.map((id) => {
        const e = byId[id]
        const d = daysLeft(dates[id])
        return <li key={id}><div className="item" style={{ gridTemplateColumns: 'minmax(0,1fr) auto' }}><span lang={e.lang}>{e.title}</span>
          {open ? <input type="date" className="input" style={{ width: 'auto' }} aria-label={`${t('learn.setDate')}: ${e.title}`} value={dates[id] ?? ''} onChange={(x) => setDate(id, x.target.value)} /> : <span className="num" style={{ fontWeight: 650 }}>{d === null ? <span className="muted"><Icon name="mock" /></span> : d === 0 ? t('learn.today') : t('learn.day', { n: d })}</span>}</div></li>
      })}</ul>
    </section>
  )
}
