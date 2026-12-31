'use client'
import { usePathname, useRouter } from 'next/navigation'
import { useEffect, useRef, useState, type ReactNode } from 'react'
import { LANGS, langName, type Key } from '@/i18n'
import { L, useT } from './I18n'
import { Icon, Plane } from './Icons'

const MAIN = ['learn', 'courses', 'bank', 'mock', 'results'] as const
const MORE = ['advisor', 'career', 'library', 'account'] as const
const TABS = ['learn', 'bank', 'results', 'advisor'] as const

export function Shell({ children }: { children: ReactNode }) {
  const { t, lang } = useT()
  const path = usePathname().replace(`/${lang}`, '') || '/'
  const here = (id: string) => (path === `/${id}` || path.startsWith(`/${id}/`) || (id === 'courses' && path.startsWith('/course/')) ? 'page' : undefined)
  const menu = useRef<HTMLDialogElement>(null)
  useEffect(() => { menu.current?.close() }, [path])
  const item = (id: string) => <L key={id} href={`/${id}`} aria-current={here(id)}><Icon name={id} />{t(`nav.${id}` as Key)}</L>
  const brand = <L href="/" className="brand"><Plane />FreePrep</L>
  return (
    <div className="app">
      <a className="btn skip" href="#main">{t('skip')}</a>
      <aside className="side">
        {brand}
        <nav className="nav" aria-label={t('nav.menu')}>{MAIN.map(item)}<hr />{MORE.map(item)}</nav>
        <div style={{ marginTop: 'auto' }}><Settings /></div>
      </aside>
      <header className="topbar">{brand}<LangSelect compact /></header>
      <main className="main" id="main" tabIndex={-1} style={{ outline: 'none' }}><div className="page">{children}</div><footer className="foot small muted">{t('legal')}</footer></main>
      <nav className="tabbar" aria-label={t('nav.menu')}>
        {TABS.map(item)}
        <button type="button" onClick={() => menu.current?.showModal()}><Icon name="more" />{t('nav.more')}</button>
      </nav>
      <dialog ref={menu} className="sheet low" aria-label={t('nav.more')} onClick={(e) => e.target === menu.current && menu.current?.close()}>
        <div className="stack">
          <div className="between"><h2>{t('nav.more')}</h2><button type="button" className="btn icon line" onClick={() => menu.current?.close()}><Icon name="close" /><span className="vh">{t('close')}</span></button></div>
          <nav className="nav">{(['courses', 'mock', 'career', 'library', 'account'] as const).map(item)}</nav>
          <Settings />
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
function Settings() {
  const { t } = useT()
  const [theme, setTheme] = useState('auto')
  useEffect(() => { try { setTheme(localStorage.getItem('theme') ?? 'auto') } catch { /* private mode */ } }, [])
  const change = (v: string) => {
    setTheme(v)
    try { if (v === 'auto') localStorage.removeItem('theme'); else localStorage.setItem('theme', v) } catch { /* private mode */ }
    if (v === 'auto') delete document.documentElement.dataset.theme
    else document.documentElement.dataset.theme = v
  }
  return (
    <div className="stack" style={{ gap: '0.75rem', paddingInline: '0.65rem' }}>
      <LangSelect />
      <label className="field"><span className="small">{t('theme')}</span>
        <select className="select" value={theme} onChange={(e) => change(e.target.value)}>{(['auto', 'light', 'dark'] as const).map((v) => <option key={v} value={v}>{t(`theme.${v}`)}</option>)}</select>
      </label>
    </div>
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
