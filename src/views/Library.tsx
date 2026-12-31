'use client'
import { useMemo, useState } from 'react'
import { useT } from '@/components/I18n'
import { Head } from '@/components/Shell'
import { Links } from '@/components/Links'
import { TRACKS, byId, trackName } from '@/lib/catalog'
import { resources, tracksOf, type Resource } from '@/lib/library'
import { useStore } from '@/lib/store'

const TYPES = ['official', 'practice', 'video', 'text', 'tool', 'info'] as const

export function Library() {
  const { t, n } = useT()
  const [q, setQ] = useState('')
  const [type, setType] = useState('')
  const [track, setTrack] = useState('')
  const { courses } = useStore()
  const list = useMemo(() => {
    const words = q.toLowerCase().split(/\s+/).filter(Boolean)
    // the reader's own courses come first
    const mine = new Set(courses.map((c) => byId[c]?.track))
    const near = (r: Resource) => (r.for.some((f) => courses.includes(f)) ? 0 : r.for.some((f) => mine.has(f)) ? 1 : 2)
    return resources.filter((r) => (!type || r.type === type) && (!track || tracksOf(r).includes(track)) && words.every((w) => `${r.title} ${r.by ?? ''} ${r.for.map((f) => byId[f]?.title ?? f).join(' ')}`.toLowerCase().includes(w)))
      .sort((a, b) => near(a) - near(b))
  }, [q, type, track, courses])
  return (
    <>
      <Head title={t('lib.title')} lead={t('lib.lead', { n: n(resources.length) })} />
      <div className="stack">
        <label><span className="vh">{t('search')}</span><input className="input" type="search" placeholder={t('search')} value={q} onChange={(e) => setQ(e.target.value)} /></label>
        <div className="libf">
          <select className="select" aria-label={t('results.exam')} value={track} onChange={(e) => setTrack(e.target.value)}><option value="">{t('all')}</option>{TRACKS.map((x) => <option key={x} value={x}>{trackName[x]}</option>)}</select>
          <div className="chips" role="group">{TYPES.map((x) => <button key={x} type="button" className="chip" aria-pressed={type === x} onClick={() => setType(type === x ? '' : x)}>{t(`lib.type.${x}`)}</button>)}</div>
        </div>
        <p className="muted small" role="status">{t('of', { a: list.length, b: resources.length })}</p>
        {!list.length && <p>{t('courses.none')}</p>}
        <Links key={`${q}/${type}/${track}`} items={list} step={40} exams />
      </div>
    </>
  )
}
