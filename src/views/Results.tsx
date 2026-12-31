'use client'
import { useSearchParams } from 'next/navigation'
import { useMemo, useState } from 'react'
import { L, useT } from '@/components/I18n'
import { Head } from '@/components/Shell'
import { Stamp } from '@/components/Stamp'
import { Icon } from '@/components/Icons'
import { TrendChart } from '@/components/TrendChart'
import { byId, catalog } from '@/lib/catalog'
import { dayKey, useStore, type Mock } from '@/lib/store'

export const percent = (m: Mock) => {
  const low = m.official ? (byId[m.course]?.scale[0] ?? 0) : 0
  return Math.round((100 * (m.score - low)) / Math.max(1, m.max - low))
}

export function Results() {
  const { t, date, list } = useT()
  const sp = useSearchParams()
  const s = useStore()
  const want = sp.get('add')
  const [open, setOpen] = useState(Boolean(want))
  const [exam, setExam] = useState('')
  const exams = useMemo(() => [...new Set(s.mocks.map((m) => m.course))].filter((id) => byId[id]), [s.mocks])
  const cur = exams.includes(exam) ? exam : (exams.find((id) => s.mocks.filter((m) => m.course === id).length > 1) ?? exams[0])
  const line = s.mocks.filter((m) => m.course === cur).sort((a, b) => a.at - b.at)
  const all = [...s.mocks].filter((m) => byId[m.course]).sort((a, b) => b.at - a.at)
  return (
    <>
      <Head title={t('results.title')} lead={t('results.lead')}><div className="row" style={{ marginTop: '0.5rem' }}><button type="button" className="btn" aria-expanded={open} onClick={() => setOpen(!open)}>{t('results.add')}</button><L className="btn line" href="/mock">{t('course.takeMock')}</L></div></Head>
      {open && <AddScore first={want && byId[want] ? want : (s.courses[0] ?? 'sat-math')} close={() => setOpen(false)} />}
      {!s.hydrated ? <p className="muted">{t('loading')}</p> : !all.length ? <div className="empty"><h2>{t('results.empty')}</h2><p className="muted">{t('results.emptyText')}</p></div> : <>
        <section aria-labelledby="trend" className="stack">
          <h2 id="trend">{t('results.trend')}</h2>
          {exams.length > 1 && <div className="chips" role="radiogroup" aria-label={t('results.exam')}>{exams.map((id) => <button key={id} type="button" role="radio" aria-checked={id === cur} className="chip" onClick={() => setExam(id)}>{byId[id].short}</button>)}</div>}
          <TrendChart name={byId[cur].title} points={line.map((m) => ({ at: m.at, value: percent(m), label: `${m.score}/${m.max}`, note: m.official ?? t('results.ours'), hollow: Boolean(m.official) }))} />
        </section>
        <section className="sect"><ul className="list">{all.map((m) => {
          const e = byId[m.course]
          return <li key={m.id}><div className="item" style={{ gridTemplateColumns: '3.4rem minmax(0,1fr) auto auto' }}>
            <Stamp exam={e} width="3.4rem" />
            <span>{m.official ? <span lang={e.lang} style={{ fontWeight: 600 }}>{e.title}</span> : <L href={`/results/${m.id}`} lang={e.lang} style={{ fontWeight: 600 }}>{e.title}</L>}<br /><span className="small muted">{list(m.official ?? t('results.ours'), date(m.at, { day: 'numeric', month: 'short', year: 'numeric' }))}</span></span>
            <span className="num" style={{ font: '750 1.6rem/1 var(--display)' }}>{m.score}<span className="muted" style={{ fontSize: '0.7em' }}>/{m.max}</span></span>
            <button type="button" className="btn icon quiet" onClick={() => confirm(t('results.deleteAsk')) && s.removeMock(m.id)}><Icon name="close" /><span className="vh">{t('remove')}</span></button></div></li>
        })}</ul></section>
      </>}
    </>
  )
}

function AddScore({ first, close }: { first: string; close: () => void }) {
  const { t } = useT()
  const { addMock, courses } = useStore()
  const [id, setId] = useState(first)
  const [test, setTest] = useState('')
  const [score, setScore] = useState('')
  const [day, setDay] = useState(dayKey())
  const [bad, setBad] = useState(false)
  const [lo, hi, step] = byId[id].scale
  const save = () => {
    const v = Number(score.replace(',', '.'))
    if (!score.trim() || !(v >= lo && v <= hi)) return setBad(true)
    addMock({ id: `o-${Date.now()}`, course: id, at: new Date(`${day || dayKey()}T12:00:00`).getTime(), score: v, max: hi, official: test.trim() || t('results.official') })
    close()
  }
  return (
    <form className="airmail stack" style={{ marginBottom: '2rem' }} noValidate onSubmit={(e) => { e.preventDefault(); save() }}>
      <h2>{t('results.add')}</h2>
      <div style={{ display: 'grid', gridTemplateColumns: 'repeat(auto-fit, minmax(min(100%, 14rem), 1fr))', gap: '1rem', alignItems: 'start' }}>
        <label className="field"><span>{t('results.exam')}</span><select className="select" value={id} onChange={(e) => { setId(e.target.value); setBad(false) }}>
          {courses.length > 0 && <optgroup label={t('learn.myCourses')}>{courses.map((c) => <option key={c} value={c}>{byId[c].title}</option>)}</optgroup>}
          <optgroup label={t('all')}>{catalog.filter((c) => !courses.includes(c.id)).map((c) => <option key={c.id} value={c.id}>{c.title}</option>)}</optgroup></select></label>
        <label className="field"><span>{t('results.test')}</span><input className="input" value={test} maxLength={80} placeholder={t('results.testHint')} onChange={(e) => setTest(e.target.value)} /></label>
        <label className="field"><span>{t('results.score')}</span><input className="input" inputMode="decimal" value={score} aria-invalid={bad} aria-describedby="scale" step={step} onChange={(e) => { setScore(e.target.value); setBad(false) }} /><span id="scale" className="small" style={{ color: bad ? 'var(--bad)' : 'var(--muted)' }} role={bad ? 'alert' : undefined}>{t(bad ? 'results.badScore' : 'results.scale', { a: lo, b: hi })}</span></label>
        <label className="field"><span>{t('results.date')}</span><input className="input" type="date" max={dayKey()} value={day} onChange={(e) => setDay(e.target.value)} /></label>
      </div>
      <div className="row"><button className="btn">{t('save')}</button><button type="button" className="btn line" onClick={close}>{t('cancel')}</button></div>
    </form>
  )
}
