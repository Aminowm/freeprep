'use client'
import { useMemo, useState } from 'react'
import { useT } from '@/components/I18n'
import { Head } from '@/components/Shell'
import { Icon } from '@/components/Icons'
import { TRACKS, byId, trackName } from '@/lib/catalog'
import { resources, type Resource } from '@/lib/library'

const TYPES = ['official', 'practice', 'video', 'text', 'tool', 'info'] as const
const tracksOf = (r: Resource) => [...new Set(r.for.map((f) => byId[f]?.track ?? f))]

export function Library() {
  const { t, n } = useT()
  const [q, setQ] = useState('')
  const [type, setType] = useState('')
  const [track, setTrack] = useState('')
  const list = useMemo(() => {
    const words = q.toLowerCase().split(/\s+/).filter(Boolean)
    return resources.filter((r) => (!type || r.type === type) && (!track || tracksOf(r).includes(track)) && words.every((w) => `${r.title} ${r.by ?? ''} ${r.for.map((f) => byId[f]?.title ?? f).join(' ')}`.toLowerCase().includes(w)))
  }, [q, type, track])
  const [shown, setShown] = useState(60)
  return (
    <>
      <Head title={t('lib.title')} lead={t('lib.lead', { n: n(resources.length) })} />
      <div className="stack">
        <label><span className="vh">{t('search')}</span><input className="input" type="search" placeholder={t('search')} value={q} onChange={(e) => setQ(e.target.value)} /></label>
        <div style={{ display: 'grid', gridTemplateColumns: 'minmax(0, 14rem) 1fr', gap: '0.75rem 1rem', alignItems: 'start' }} className="libf">
          <select className="select" aria-label={t('results.exam')} value={track} onChange={(e) => setTrack(e.target.value)}><option value="">{t('all')}</option>{TRACKS.map((x) => <option key={x} value={x}>{trackName[x]}</option>)}</select>
          <div className="chips" role="group">{TYPES.map((x) => <button key={x} type="button" className="chip" aria-pressed={type === x} onClick={() => setType(type === x ? '' : x)}>{t(`lib.type.${x}`)}</button>)}</div>
        </div>
        <p className="muted small" role="status">{t('of', { a: Math.min(shown, list.length), b: list.length })}</p>
        {!list.length && <p>{t('courses.none')}</p>}
        <ul className="list">{list.slice(0, shown).map((r) => (
          <li key={r.url}><a className="item" style={{ gridTemplateColumns: 'minmax(0,1fr) auto' }} href={r.url} target="_blank" rel="noopener noreferrer">
            <span><span lang={r.lang} style={{ fontWeight: 600, color: 'var(--sky)' }}>{r.title}</span><br /><span className="small muted">{[r.by, tracksOf(r).map((x) => trackName[x] ?? x).slice(0, 4).join(', '), t(`lib.type.${r.type}`), r.part ? t('lib.partly') : ''].filter(Boolean).join('. ')}</span></span>
            <span className="muted"><Icon name="out" /><span className="vh">{t('lib.opens')}</span></span></a></li>))}</ul>
        {list.length > shown && <button type="button" className="btn line" style={{ justifySelf: 'start' }} onClick={() => setShown(shown + 60)}>{t('nav.more')}</button>}
      </div>
    </>
  )
}
