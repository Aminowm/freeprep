'use client'
import { useMemo, useState } from 'react'
import { useT } from './I18n'
import { Icon } from './Icons'
import { trackName } from '@/lib/catalog'
import { tracksOf, type Resource } from '@/lib/library'

/** List of outside materials. The language is named when it is not the reader's own. */
export function Links({ items, step = 12, exams = false }: { items: Resource[]; step?: number; exams?: boolean }) {
  const { t, lang, list } = useT()
  const [shown, setShown] = useState(step)
  const names = useMemo(() => new Intl.DisplayNames(lang, { type: 'language' }), [lang])
  return (
    <>
      <ul className="list">{items.slice(0, shown).map((r) => (
        <li key={r.url}><a className="item" style={{ gridTemplateColumns: 'minmax(0,1fr) auto' }} href={r.url} target="_blank" rel="noopener noreferrer">
          <span><bdi lang={r.lang} style={{ fontWeight: 600, color: 'var(--sky)' }}>{r.title}</bdi><br /><span className="small muted">{list(
            t(`lib.type.${r.type}`), r.by !== r.title && r.by, exams && tracksOf(r).map((x) => trackName[x] ?? x).filter((x) => !r.title.includes(x) && x !== r.by).slice(0, 3).join(', '),
            r.lang !== lang && names.of(r.lang), r.part && t('lib.partly').toLocaleLowerCase(lang))}</span></span>
          <span className="muted"><Icon name="out" /><span className="vh">{t('lib.opens')}</span></span></a></li>
      ))}</ul>
      {items.length > shown && <button type="button" className="btn line" style={{ marginTop: '0.75rem', justifySelf: 'start' }} onClick={() => setShown(shown + Math.max(step * 2, 24))}>{t('nav.more')}</button>}
    </>
  )
}
