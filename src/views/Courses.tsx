'use client'
import { useMemo, useRef, useState } from 'react'
import { L, useT } from '@/components/I18n'
import { Head } from '@/components/Shell'
import { Stamp } from '@/components/Stamp'
import { Icon } from '@/components/Icons'
import { MAX_DIRS, TRACKS, allDirs, byId, byIdKk, dirTrack, faceOf, inside, trackName, type Dir } from '@/lib/catalog'
import { useDirs, useExams } from '@/lib/exams'
import { courseProgress } from '@/lib/progress'
import { useStore } from '@/lib/store'

const plain = (s: string) => s.toLowerCase().normalize('NFKD').replace(/[\u0300-\u036f]/g, '')
const subjects = (d: Dir) => (d.bundle ? Object.values(byId).filter((e) => e.track === d.id).map((e) => e.id) : d.courses)
const index = allDirs.map((d) => ({ d, deep: subjects(d).some((c) => byId[c].deep), text: plain([d.id, trackName[dirTrack(d)], ...subjects(d).flatMap((c) => [byId[c], byIdKk[c]].flatMap((e) => [e.short, e.title, ...e.units.flatMap((u) => [u.name, ...u.topics])]))].join(' ')) }))

export function Courses() {
  const { t, list } = useT()
  const s = useStore()
  const mine = useDirs()
  const { ex } = useExams()
  const [q, setQ] = useState('')
  const [track, setTrack] = useState('')
  const [asking, setAsking] = useState('')
  const dlg = useRef<HTMLDialogElement>(null)
  const found = useMemo(() => {
    const words = plain(q).split(/\s+/).filter(Boolean)
    return index.filter(({ d, text }) => (!track || dirTrack(d) === track) && words.every((w) => text.includes(w)))
  }, [q, track])
  const toggle = (id: string) => { if (!s.toggleDir(id)) { setAsking(id); dlg.current?.showModal() } }
  const slots = Array.from({ length: MAX_DIRS }, (_, i) => mine[i])
  return (
    <>
      <Head title={t('courses.title')} lead={t('courses.lead')} />
      <ul aria-label={t('learn.mine')} className="slots">
        {slots.map((d, i) => (
          <li key={d?.id ?? i} className="stack" style={{ gap: '0.3rem' }}>
            {d ? <>
              <L href={`/my/${d.id}`} aria-label={faceOf(d, ex).title}><Stamp exam={faceOf(d, ex)} value={Math.round(d.courses.reduce((a, c) => a + courseProgress(ex[c], s).value, 0) / d.courses.length)} width="100%" /></L>
              <button type="button" className="btn quiet small" style={{ padding: 0 }} onClick={() => s.toggleDir(d.id)}>{t('remove')}<span className="vh"> {faceOf(d, ex).title}</span></button>
            </> : <span className="free muted small">{t('learn.freeSlot')}</span>}
          </li>
        ))}
      </ul>
      {mine.length > 0 ? <div className="row" style={{ marginTop: '1.25rem' }}><L className="btn go" href="/learn">{t('courses.done')}</L></div> : <p className="aside" style={{ marginTop: '1.25rem', maxWidth: '62ch' }}>{t('courses.unsure')} <L href="/career">{t('nav.career')}</L></p>}
      <section className="sect">
        <label className="field"><span className="vh">{t('courses.search')}</span><input className="input" type="search" placeholder={t('courses.search')} value={q} onChange={(e) => setQ(e.target.value)} /></label>
        <div className="chips" role="group" aria-label={t('results.exam')}>
          <button type="button" className="chip" aria-pressed={!track} onClick={() => setTrack('')}>{t('all')}</button>
          {TRACKS.map((x) => <button key={x} type="button" className="chip" aria-pressed={track === x} onClick={() => setTrack(track === x ? '' : x)}>{trackName[x]}</button>)}
        </div>
        <p className="vh" role="status">{t('courses.found', { n: found.length })}</p>
        {!found.length && <p>{t('courses.none')}</p>}
        {[true, false].map((deep) => {
          const some = found.filter((x) => x.deep === deep)
          return some.length > 0 && (
            <div key={String(deep)} style={{ marginTop: '0.75rem' }}>
              <h2>{t(deep ? 'courses.full' : 'courses.guide')}</h2>
              <p className="muted" style={{ marginBlock: '0.3rem 0.75rem' }}>{t(deep ? 'courses.fullHint' : 'courses.guideHint')}</p>
              <ul className="list">{some.map(({ d }) => {
                const on = mine.some((x) => x.id === d.id), f = faceOf(d, ex)
                return (
                  <li key={d.id}><div className="item" style={{ gridTemplateColumns: 'minmax(0, 1fr) auto' }}>
                    <span><L href={on ? `/my/${d.id}` : `/course/${d.courses[0]}`} lang={f.lang} style={{ fontWeight: 650 }}>{f.title}</L><br /><span className="small muted" lang={f.lang}>{d.bundle ? list(...subjects(d).slice(0, 6).map((c) => inside(ex[c]))) : ex[d.id].units.slice(0, 3).map((u) => u.name).join(', ')}</span></span>
                    <button type="button" className={`btn ${on ? '' : 'line'}`} aria-pressed={on} onClick={() => toggle(d.id)}>{on ? <><Icon name="check" /><span className="vh">{t('course.inMine')}: {f.title}</span></> : <>{t('add')}<span className="vh"> {f.title}</span></>}</button>
                  </div></li>
                )
              })}</ul>
            </div>
          )
        })}
      </section>
      <SwapDialog dlg={dlg} into={asking} />
    </>
  )
}

export function SwapDialog({ dlg, into }: { dlg: React.RefObject<HTMLDialogElement | null>; into: string }) {
  const { t } = useT()
  const s = useStore()
  const mine = useDirs()
  const { ex } = useExams()
  const face = allDirs.find((d) => d.id === into)
  return (
    <dialog ref={dlg} className="sheet" aria-labelledby="swap" onClick={(e) => e.target === dlg.current && dlg.current?.close()}>
      <div className="stack">
        <h2 id="swap">{t('courses.swap', { name: face ? faceOf(face, ex).short : '' })}</h2>
        <ul className="list">{mine.map((d) => { const f = faceOf(d, ex); return <li key={d.id}><button type="button" className="item" style={{ width: '100%', border: 0, background: 'none', textAlign: 'start', gridTemplateColumns: '3.2rem 1fr' }} onClick={() => { if (into) s.swapDir(d.id, into); dlg.current?.close() }}><Stamp exam={f} width="3.2rem" /><span lang={f.lang}>{f.title}</span></button></li> })}</ul>
        <button type="button" className="btn line" onClick={() => dlg.current?.close()}>{t('cancel')}</button>
      </div>
    </dialog>
  )
}
