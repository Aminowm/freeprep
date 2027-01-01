'use client'
import { useMemo, useState } from 'react'
import { useT } from '@/components/I18n'
import { Head } from '@/components/Shell'
import { Links } from '@/components/Links'
import { DirTabs } from '@/components/Dirs'
import { byId, dirTrack } from '@/lib/catalog'
import { useDirs } from '@/lib/exams'
import { resources } from '@/lib/library'

const TYPES = ['official', 'practice', 'video', 'text', 'tool', 'info'] as const

export function Library() {
  const { t, n } = useT()
  const [q, setQ] = useState('')
  const [type, setType] = useState('')
  const [track, setTrack] = useState('')
  const dirs = useDirs()
  // Only the student's own directions. The rest would just be in the way.
  const mine = useMemo(() => {
    const at = track ? dirs.filter((d) => d.id === track) : dirs
    if (!at.length) return resources
    const own = new Set(at.flatMap((d) => d.courses)), tracks = new Set(at.map(dirTrack))
    const near = (f: string[]) => (f.some((x) => own.has(x)) ? 0 : f.some((x) => tracks.has(x)) ? 1 : 2)
    return resources.filter((r) => near(r.for) < 2 || r.type === 'info').sort((a, b) => near(a.for) - near(b.for))
  }, [dirs, track])
  const list = useMemo(() => {
    const words = q.toLowerCase().split(/\s+/).filter(Boolean)
    return mine.filter((r) => (!type || r.type === type) && words.every((w) => `${r.title} ${r.by ?? ''} ${r.for.map((f) => byId[f]?.title ?? f).join(' ')}`.toLowerCase().includes(w)))
  }, [q, type, mine])
  return (
    <>
      <Head title={t('lib.title')} lead={t(dirs.length ? 'lib.leadMine' : 'lib.lead', { n: n(mine.length) })} />
      <DirTabs value={track} set={setTrack} all={t('all')} />
      <div className="stack">
        <label><span className="vh">{t('search')}</span><input className="input" type="search" placeholder={t('search')} value={q} onChange={(e) => setQ(e.target.value)} /></label>
        <div className="chips" role="group">{TYPES.map((x) => <button key={x} type="button" className="chip" aria-pressed={type === x} onClick={() => setType(type === x ? '' : x)}>{t(`lib.type.${x}`)}</button>)}</div>
        <p className="muted small" role="status">{t('of', { a: list.length, b: mine.length })}</p>
        {!list.length && <p>{t('courses.none')}</p>}
        <Links key={`${q}/${type}/${track}`} items={list} step={40} exams />
      </div>
    </>
  )
}
