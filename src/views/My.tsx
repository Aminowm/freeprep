'use client'
import { useEffect, useMemo, useState } from 'react'
import { L, useT } from '@/components/I18n'
import { Head } from '@/components/Shell'
import { Stamp } from '@/components/Stamp'
import { Icon } from '@/components/Icons'
import { Links } from '@/components/Links'
import { LevelMark } from '@/components/Level'
import { BUNDLES, catalog, dirTrack, faceOf, inside, type Dir } from '@/lib/catalog'
import { useDirs, useExams } from '@/lib/exams'
import { linksFor } from '@/lib/library'
import { mocksOf, runKey } from '@/lib/mocks'
import { courseProgress, daysLeft, nextStep, weakTopics } from '@/lib/progress'
import { percent, useStore } from '@/lib/store'
import { Hard } from './Mocks'

/** The student's own window for one direction. Everything here belongs to this exam and nothing else. */
export function My({ id }: { id: string }) {
  const { t, lang } = useT()
  const s = useStore()
  const dirs = useDirs()
  const { ex } = useExams()
  const dir = dirs.find((d) => d.id === id)
  const mocks = useMemo(() => (dir ? mocksOf(dir, ex) : []), [dir, ex])
  const [going, setGoing] = useState<string[]>([])
  useEffect(() => { try { setGoing(mocks.filter((m) => localStorage.getItem(runKey(m.key))).map((m) => m.key)) } catch { /* private mode */ } }, [mocks])
  if (!s.hydrated) return <p className="muted">{t('loading')}</p>
  if (!dir) return <div className="empty"><h1>{t('my.none')}</h1><L className="btn" href="/courses">{t('learn.choose')}</L></div>
  const face = faceOf(dir, ex)
  const subjects = dir.courses.map((c) => ({ e: ex[c], p: courseProgress(ex[c], s), step: nextStep(ex[c], s) }))
  const value = Math.round(subjects.reduce((a, x) => a + x.p.value, 0) / subjects.length)
  const days = daysLeft(s.dates[id])
  const step = subjects.find((x) => x.step?.why === 'weak')?.step ?? [...subjects].filter((x) => x.step && x.e.deep).sort((a, b) => a.p.value - b.p.value)[0]?.step ?? subjects.find((x) => x.step)?.step
  const weak = weakTopics({ ...s, courses: dir.courses }, 5, ex)
  const full = mocks.filter((m) => m.full), strip = full.length ? full : mocks.filter((m) => m.courses[0] === mocks[0]?.courses[0])
  const links = [...new Map(dir.courses.flatMap((c) => linksFor(ex[c], lang)).map((r) => [r.url, r])).values()]
  const first = dir.courses.find((c) => ex[c].deep) ?? dir.courses[0]
  return (
    <>
      <div className="myhead">
        <Stamp exam={face} value={value} width="clamp(5.5rem, 15vw, 8rem)" />
        <Head title={<span lang={face.lang}>{face.title}</span>}>
          <p>{t('learn.mastery', { n: value })}{days !== null && <>. {t('my.days', { n: days })}</>}</p>
          <label className="row small"><span>{t('learn.setDate')}</span><input type="date" className="input" style={{ width: 'auto' }} value={s.dates[id] ?? ''} onChange={(e) => s.setDate(id, e.target.value)} /></label>
        </Head>
      </div>
      <nav className="quick" aria-label={face.title}>
        <L href={`/bank?course=${first}`}><Icon name="bank" />{t('nav.bank')}</L><L href={`/mock?dir=${id}`}><Icon name="mock" />{t('nav.mock')}</L><L href="/results"><Icon name="results" />{t('nav.results')}</L><L href="/advisor"><Icon name="advisor" />{t('nav.advisor')}</L>
      </nav>
      {step && <section className="airmail" aria-labelledby="next"><div className="between"><div><p className="muted" id="next">{t('learn.next')}</p><h2 lang={step.exam.lang} style={{ marginTop: '0.3rem' }}>{step.topic.name}</h2><p style={{ marginTop: '0.3rem' }}>{dir.bundle && <><span lang={step.exam.lang}>{inside(step.exam)}</span>. </>}{t(`learn.why.${step.why}`)}</p></div>
        <L className="btn go big" href={`/course/${step.exam.id}/${step.topic.id}`}>{t('continue')}</L></div></section>}

      <section className="sect" aria-labelledby="parts"><h2 id="parts">{t(dir.bundle ? 'my.subjects' : 'course.topics')}</h2>
        {dir.bundle && <Subjects dir={dir} />}
        {dir.bundle ? <ul className="list">{subjects.map(({ e, p }) => <li key={e.id}><L className="item subj" href={`/course/${e.id}`}><span><b lang={e.lang}>{inside(e)}</b><br /><span className="small muted">{t('my.topics', { a: p.done, b: p.topics.length })}</span></span><span className="bar"><i style={{ width: `${p.value}%` }} /></span><span className="num" style={{ textAlign: 'end' }}>{p.value}%</span></L></li>)}</ul>
          : <>{subjects[0].e.units.map((u, i) => <details key={i} className="unit" open={i === Number(step?.topic.id.split('.')[0] ?? 1) - 1}><summary lang={face.lang}>{u.name}</summary><ul className="list">{u.topics.map((name, j) => { const k = subjects[0].p.topics.findIndex((x) => x.id === `${i + 1}.${j + 1}`); return <li key={j}><L className="item" style={{ gridTemplateColumns: 'minmax(0,1fr) auto' }} href={`/course/${id}/${i + 1}.${j + 1}`}><span lang={face.lang}>{name}</span><LevelMark level={subjects[0].p.levels[k]} /></L></li> })}</ul></details>)}</>}
      </section>

      {strip.length > 0 && <section className="sect" aria-labelledby="mk"><div className="between"><h2 id="mk">{t('mock.title')}{!full.length && dir.bundle && <>: <span lang={ex[strip[0].courses[0]].lang}>{inside(ex[strip[0].courses[0]])}</span></>}</h2><L href={`/mock?dir=${id}`}>{t('my.allMocks')}</L></div>
        <ol className="strip">{strip.map((m) => { const last = s.mocks.filter((x) => x.key === m.key).at(-1), on = going.includes(m.key); return <li key={m.key}><L href={last && !on ? `/results/${last.id}` : `/mock/${m.key}`} className={last ? 'done' : ''} aria-label={`${t('mock.paper', { n: m.n })}, ${t(`q.d${m.d}`)}${last ? `, ${percent(last)}%` : ''}`}><b className="num">{m.n}</b><Hard d={m.d} /><span className="small num">{on ? t('mock.going') : last ? `${percent(last)}%` : t(`q.d${m.d}`)}</span></L></li> })}</ol></section>}

      {weak.length > 0 && <section className="sect" aria-labelledby="weak"><h2 id="weak">{t('learn.weak')}</h2><ul className="list">{weak.map((w) => <li key={w.exam.id + w.topic.id}><L className="item" style={{ gridTemplateColumns: '1fr auto' }} href={`/course/${w.exam.id}/${w.topic.id}`}><span lang={w.exam.lang}>{w.topic.name}</span><span className="num">{Math.round(w.acc * 100)}%</span></L></li>)}</ul></section>}

      <section className="sect" aria-labelledby="mat"><h2 id="mat">{t('my.materials')}</h2><Links items={links} step={8} /></section>
    </>
  )
}

/** Which subjects of a big exam the student takes. */
function Subjects({ dir }: { dir: Dir }) {
  const { t } = useT()
  const s = useStore()
  const { ex } = useExams()
  const base = BUNDLES[dir.id].base
  const extra = catalog.filter((e) => e.track === dirTrack(dir) && !base.includes(e.id)).map((e) => ex[e.id])
  if (!extra.length) return null
  const max = dir.id === 'ENT' ? 2 : 99
  const mine = dir.courses.filter((c) => !base.includes(c))
  // With both places taken, a new profile subject replaces the one chosen first.
  const flip = (id: string) => s.setSubjects(dir.id, [...base, ...(mine.includes(id) ? mine.filter((x) => x !== id) : [...mine, id].slice(-max))])
  return (
    <div><p className="muted" style={{ marginBottom: '0.6rem' }}>{t(dir.id === 'ENT' ? 'my.profile' : 'my.pick')}</p>
      <div className="chips" role="group">{extra.map((e) => { const on = mine.includes(e.id); return <button key={e.id} type="button" className="chip" aria-pressed={on} lang={e.lang} disabled={on && mine.length === 1 && !base.length} onClick={() => flip(e.id)}>{on && <Icon name="check" />}{inside(e)}</button> })}</div></div>
  )
}
