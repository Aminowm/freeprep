'use client'
import { useSearchParams } from 'next/navigation'
import { useMemo, useState } from 'react'
import { L, useT } from '@/components/I18n'
import { Head } from '@/components/Shell'
import { Stamp } from '@/components/Stamp'
import { Icon } from '@/components/Icons'
import { TrendChart } from '@/components/TrendChart'
import { DirTabs } from '@/components/Dirs'
import { byId, catalog, dirIdOf, dirsOf, faceOf } from '@/lib/catalog'
import { useDirs, useExams } from '@/lib/exams'
import { dayKey, percent, useStore } from '@/lib/store'
import { Hard } from './Mocks'

export function Results() {
  const { t, date, list } = useT()
  const sp = useSearchParams()
  const s = useStore()
  const want = sp.get('add')
  const [open, setOpen] = useState(Boolean(want))
  const [exam, setExam] = useState('')
  const { ex } = useExams()
  const dirs = useDirs()
  const [dir, setDir] = useState('')
  const mocks = useMemo(() => s.mocks.filter((m) => byId[m.course] && (dir ? dirIdOf(m.course) === dir : true)), [s.mocks, dir])
  // A full exam and a single subject have different scales, so each gets its own line.
  const lineOf = (m: { course: string; subs?: unknown }) => (m.subs ? dirIdOf(m.course) : m.course)
  const face = (id: string) => (byId[id] ? ex[id] : faceOf(dirsOf(s.courses).find((d) => d.id === id) ?? { id, bundle: true, courses: [] }, ex))
  const exams = useMemo(() => [...new Set(mocks.map(lineOf))], [mocks])
  const cur = exams.includes(exam) ? exam : (exams.find((id) => mocks.filter((m) => lineOf(m) === id).length > 1) ?? exams[0])
  const line = mocks.filter((m) => lineOf(m) === cur).sort((a, b) => a.at - b.at)
  const all = [...mocks].sort((a, b) => b.at - a.at)
  return (
    <>
      <Head title={t('results.title')} lead={t('results.lead')}><div className="row" style={{ marginTop: '0.5rem' }}><button type="button" className="btn" aria-expanded={open} onClick={() => setOpen(!open)}>{t('results.add')}</button><L className="btn line" href="/mock">{t('course.takeMock')}</L></div></Head>
      {open && <AddScore first={want && byId[want] ? want : (s.courses[0] ?? 'sat-math')} close={() => setOpen(false)} />}
      {s.hydrated && s.mocks.length > 0 && dirs.length > 1 && <DirTabs value={dir} set={setDir} all={t('all')} />}
      {!s.hydrated ? <p className="muted">{t('loading')}</p> : !all.length ? <div className="empty"><h2>{t('results.empty')}</h2><p className="muted">{t('results.emptyText')}</p></div> : <>
        <section aria-labelledby="trend" className="stack">
          <h2 id="trend">{t('results.trend')}</h2>
          {exams.length > 1 && <div className="chips" role="radiogroup" aria-label={t('results.exam')}>{exams.map((id) => <button key={id} type="button" role="radio" aria-checked={id === cur} className="chip" onClick={() => setExam(id)}>{face(id).short}</button>)}</div>}
          <TrendChart name={face(cur).title} points={line.map((m) => ({ at: m.at, value: percent(m), label: `${m.score}/${m.max}`, note: m.official ?? t('results.ours'), hollow: Boolean(m.official) }))} />
        </section>
        <section className="sect"><ul className="list">{all.map((m) => {
          const e = m.subs ? face(lineOf(m)) : ex[m.course]
          return <li key={m.id}><div className="item" style={{ gridTemplateColumns: '3.4rem minmax(0,1fr) auto auto' }}>
            <Stamp exam={e} width="3.4rem" />
            <span>{m.official ? <span lang={e.lang} style={{ fontWeight: 600 }}>{e.title}</span> : <L href={`/results/${m.id}`} lang={e.lang} style={{ fontWeight: 600 }}>{e.title}</L>}<br /><span className="small muted">{m.d && <><Hard d={m.d} /> </>}{list(m.official ?? (m.key ? t('mock.paper', { n: m.key.slice(m.key.lastIndexOf('.') + 1) }) : t('results.ours')), date(m.at, { day: 'numeric', month: 'short', year: 'numeric' }))}</span></span>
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
          {courses.length > 0 && <optgroup label={t('learn.mine')}>{courses.map((c) => <option key={c} value={c}>{byId[c].title}</option>)}</optgroup>}
          {!courses.length && catalog.map((c) => <option key={c.id} value={c.id}>{c.title}</option>)}</select></label>
        <label className="field"><span>{t('results.test')}</span><input className="input" value={test} maxLength={80} placeholder={t('results.testHint')} onChange={(e) => setTest(e.target.value)} /></label>
        <label className="field"><span>{t('results.score')}</span><input className="input" inputMode="decimal" value={score} aria-invalid={bad} aria-describedby="scale" step={step} onChange={(e) => { setScore(e.target.value); setBad(false) }} /><span id="scale" className="small" style={{ color: bad ? 'var(--bad)' : 'var(--muted)' }} role={bad ? 'alert' : undefined}>{t(bad ? 'results.badScore' : 'results.scale', { a: lo, b: hi })}</span></label>
        <label className="field"><span>{t('results.date')}</span><input className="input" type="date" max={dayKey()} value={day} onChange={(e) => setDay(e.target.value)} /></label>
      </div>
      <div className="row"><button className="btn">{t('save')}</button><button type="button" className="btn line" onClick={close}>{t('cancel')}</button></div>
    </form>
  )
}
