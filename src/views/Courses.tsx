'use client'
import { useMemo, useRef, useState } from 'react'
import { L, useT } from '@/components/I18n'
import { Head } from '@/components/Shell'
import { Stamp } from '@/components/Stamp'
import { Icon } from '@/components/Icons'
import { MAX_COURSES, TRACKS, byId, catalog, trackName } from '@/lib/catalog'
import type { Exam } from '@/lib/types'
import { useStore } from '@/lib/store'
import { courseProgress } from '@/lib/progress'

const plain = (s: string) => s.toLowerCase().normalize('NFKD').replace(/[\u0300-\u036f]/g, '')
const index = catalog.map((e) => ({ e, text: plain([e.short, e.title, trackName[e.track], e.track, ...e.units.flatMap((u) => [u.name, ...u.topics])].join(' ')) }))

export function Courses() {
  const { t } = useT()
  const s = useStore()
  const [q, setQ] = useState('')
  const [track, setTrack] = useState('')
  const [asking, setAsking] = useState<Exam | null>(null)
  const dlg = useRef<HTMLDialogElement>(null)
  const found = useMemo(() => {
    const words = plain(q).split(/\s+/).filter(Boolean)
    return index.filter(({ e, text }) => (!track || e.track === track) && words.every((w) => text.includes(w))).map((x) => x.e)
  }, [q, track])
  const toggle = (e: Exam) => { if (!s.toggleCourse(e.id)) { setAsking(e); dlg.current?.showModal() } }
  const slots = Array.from({ length: MAX_COURSES }, (_, i) => byId[s.courses[i]])
  return (
    <>
      <Head title={t('courses.title')} lead={t('courses.lead')} />
      <ul aria-label={t('learn.myCourses')} style={{ display: 'grid', gridTemplateColumns: 'repeat(5, minmax(0, 7.5rem))', gap: 'clamp(0.4rem, 1.6vw, 1rem)' }}>
        {slots.map((e, i) => (
          <li key={e?.id ?? i} className="stack" style={{ gap: '0.3rem' }}>
            {e ? <>
              <L href={`/course/${e.id}`} aria-label={e.title}><Stamp exam={e} value={courseProgress(e, s).value} width="100%" /></L>
              <button type="button" className="btn quiet small" style={{ padding: 0 }} onClick={() => s.toggleCourse(e.id)}>{t('remove')}<span className="vh"> {e.title}</span></button>
            </> : <span className="muted small" style={{ display: 'grid', placeItems: 'center', aspectRatio: '5 / 6', border: '2px dashed var(--line-strong)', borderRadius: 4, textAlign: 'center', padding: 4 }}>{t('learn.freeSlot')}</span>}
          </li>
        ))}
      </ul>
      <section className="sect">
        <label className="field"><span className="vh">{t('courses.search')}</span><input className="input" type="search" placeholder={t('courses.search')} value={q} onChange={(e) => setQ(e.target.value)} /></label>
        <div className="chips" role="group" aria-label={t('results.exam')}>
          <button type="button" className="chip" aria-pressed={!track} onClick={() => setTrack('')}>{t('all')}</button>
          {TRACKS.map((x) => <button key={x} type="button" className="chip" aria-pressed={track === x} onClick={() => setTrack(track === x ? '' : x)}>{trackName[x]}</button>)}
        </div>
        <p className="vh" role="status">{t('courses.found', { n: found.length })}</p>
        {!found.length && <p>{t('courses.none')}</p>}
        {[true, false].map((deep) => {
          const list = found.filter((e) => Boolean(e.deep) === deep)
          return list.length > 0 && (
            <div key={String(deep)} style={{ marginTop: '0.75rem' }}>
              <h2>{t(deep ? 'courses.full' : 'courses.guide')}</h2>
              <p className="muted" style={{ marginBlock: '0.3rem 0.75rem' }}>{t(deep ? 'courses.fullHint' : 'courses.guideHint')}</p>
              <ul className="list">{list.map((e) => {
                const on = s.courses.includes(e.id)
                return (
                  <li key={e.id}><div className="item" style={{ gridTemplateColumns: 'minmax(0, 1fr) auto' }}>
                    <span><L href={`/course/${e.id}`} lang={e.lang} style={{ fontWeight: 600 }}>{e.title}</L><br /><span className="small muted" lang={e.lang}>{e.units.slice(0, 3).map((u) => u.name).join(', ')}</span></span>
                    <button type="button" className={`btn ${on ? '' : 'line'}`} aria-pressed={on} onClick={() => toggle(e)}>{on ? <><Icon name="check" /><span className="vh">{t('course.inMine')}: {e.title}</span></> : <>{t('add')}<span className="vh"> {e.title}</span></>}</button>
                  </div></li>
                )
              })}</ul>
            </div>
          )
        })}
      </section>
      <SwapDialog dlg={dlg} exam={asking} />
    </>
  )
}

export function SwapDialog({ dlg, exam }: { dlg: React.RefObject<HTMLDialogElement | null>; exam: Exam | null }) {
  const { t } = useT()
  const s = useStore()
  return (
    <dialog ref={dlg} className="sheet" aria-labelledby="swap" onClick={(e) => e.target === dlg.current && dlg.current?.close()}>
      <div className="stack">
        <h2 id="swap">{t('courses.swap', { name: exam?.short ?? '' })}</h2>
        <ul className="list">{s.courses.map((id) => <li key={id}><button type="button" className="item" style={{ width: '100%', border: 0, background: 'none', textAlign: 'start', gridTemplateColumns: '3.2rem 1fr' }} onClick={() => { if (exam) s.swapCourse(id, exam.id); dlg.current?.close() }}><Stamp exam={byId[id]} width="3.2rem" /><span lang={byId[id].lang}>{byId[id].title}</span></button></li>)}</ul>
        <button type="button" className="btn line" onClick={() => dlg.current?.close()}>{t('cancel')}</button>
      </div>
    </dialog>
  )
}
