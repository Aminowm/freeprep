'use client'
import { usePathname, useRouter } from 'next/navigation'
import { useEffect, useRef, type ReactNode } from 'react'
import { LANGS, langName, type Key } from '@/i18n'
import { L, useT } from './I18n'
import { dirIdOf, faceOf } from '@/lib/catalog'
import { stampColor } from '@/lib/colors'
import { useDirs, useExams } from '@/lib/exams'
import { Gate } from './Gate'
import { Glyph, Icon, Plane } from './Icons'

const MAIN = ['bank', 'mock', 'results', 'library'] as const
const HELP = ['advisor', 'career'] as const
const TABS = ['learn', 'bank', 'mock', 'results'] as const

/** The menu knows only the student's own directions. The full list of exams lives on one separate page. */
export function Shell({ children }: { children: ReactNode }) {
  const { t, lang } = useT()
  const path = usePathname().replace(`/${lang}`, '') || '/'
  const dirs = useDirs()
  const { ex } = useExams()
  const open = path.startsWith('/course/') ? dirIdOf(path.split('/')[2]) : path.startsWith('/my/') ? path.split('/')[2] : ''
  const here = (id: string) => (path === `/${id}` || path.startsWith(`/${id}/`) ? 'page' : undefined)
  const menu = useRef<HTMLDialogElement>(null)
  useEffect(() => { menu.current?.close() }, [path])
  const item = (id: string) => <L key={id} href={`/${id}`} aria-current={here(id)}><Icon name={id} />{t(`nav.${id}` as Key)}</L>
  const mine = (
    <div><p className="navname">{t('learn.mine')}</p><nav className="nav" aria-label={t('learn.mine')}>
      {dirs.map((d) => { const f = faceOf(d, ex); return <L key={d.id} href={`/my/${d.id}`} aria-current={open === d.id ? 'page' : undefined}><i className="chipstamp" style={{ background: stampColor(f) }}><Glyph name={f.glyph} /></i><span lang={f.lang}>{f.short}</span></L> })}
      <L href="/courses" aria-current={here('courses')}><Icon name="courses" />{t(dirs.length ? 'learn.change' : 'learn.choose')}</L></nav></div>
  )
  const brand = <L href="/" className="brand"><Plane />FreePrep</L>
  return (
    <div className="app">
      <a className="btn skip" href="#main">{t('skip')}</a>
      <aside className="side">
        {brand}
        <nav className="nav" aria-label={t('nav.menu')}>{item('learn')}</nav>
        {mine}
        <nav className="nav" aria-label={t('nav.more')}>{MAIN.map(item)}<hr />{HELP.map(item)}{item('settings')}</nav>
      </aside>
      <header className="topbar">{brand}<L className="btn icon quiet" href="/settings"><Icon name="settings" /><span className="vh">{t('nav.settings')}</span></L></header>
      <main className="main" id="main" tabIndex={-1} style={{ outline: 'none' }}><div className="page"><Gate>{children}</Gate></div><footer className="foot small muted">{t('legal')}</footer></main>
      <nav className="tabbar" aria-label={t('nav.menu')}>
        {TABS.map(item)}
        <button type="button" onClick={() => menu.current?.showModal()}><Icon name="more" />{t('nav.more')}</button>
      </nav>
      <dialog ref={menu} className="sheet low" aria-label={t('nav.more')} onClick={(e) => e.target === menu.current && menu.current?.close()}>
        <div className="stack">
          <div className="between"><h2>{t('nav.more')}</h2><button type="button" className="btn icon line" onClick={() => menu.current?.close()}><Icon name="close" /><span className="vh">{t('close')}</span></button></div>
          {mine}
          <nav className="nav"><hr />{(['library', 'advisor', 'career', 'settings'] as const).map(item)}</nav>
        </div>
      </dialog>
    </div>
  )
}

export function LangSelect({ compact }: { compact?: boolean }) {
  const { t, lang } = useT()
  const path = usePathname()
  const router = useRouter()
  return (
    <label className={compact ? '' : 'field'}>
      <span className={compact ? 'vh' : 'small'}>{t('language')}</span>
      <select className="select" value={lang} onChange={(e) => { document.cookie = `lang=${e.target.value};path=/;max-age=31536000;samesite=lax`; router.push(path.replace(`/${lang}`, `/${e.target.value}`), { scroll: false }) }}>
        {LANGS.map((l) => <option key={l} value={l} lang={l}>{langName[l]}</option>)}
      </select>
    </label>
  )
}
/** Same frame on every page, so the page is readable before saved progress is loaded. */
export function Head({ title, lead, children }: { title: ReactNode; lead?: ReactNode; children?: ReactNode }) {
  return <header className="head"><h1>{title}</h1>{lead && <p>{lead}</p>}{children}</header>
}
export function LoadState({ error, retry }: { error?: boolean; retry: () => void }) {
  const { t } = useT()
  return error ? <div className="empty" role="alert"><p>{t('loadError')}</p><button type="button" className="btn line" onClick={retry}>{t('retry')}</button></div> : <p className="muted" role="status">{t('loading')}</p>
}
