import '@fontsource-variable/sofia-sans'
import '@fontsource-variable/sofia-sans-extra-condensed'
import '../globals.css'
import type { Metadata, Viewport } from 'next'
import { notFound } from 'next/navigation'
import type { ReactNode } from 'react'
import { LANGS, dirOf, getDict, isLang } from '@/i18n'
import { I18n } from '@/components/I18n'
import { Boot } from '@/components/Boot'
import { SITE } from '@/lib/site'

type P = { params: Promise<{ lang: string }> }
export const generateStaticParams = () => LANGS.map((lang) => ({ lang }))
export const viewport: Viewport = { width: 'device-width', initialScale: 1, viewportFit: 'cover', themeColor: [{ media: '(prefers-color-scheme: light)', color: '#f5f9fc' }, { media: '(prefers-color-scheme: dark)', color: '#0f1d2c' }] }

export async function generateMetadata({ params }: P): Promise<Metadata> {
  const { lang } = await params
  if (!isLang(lang)) return {}
  const d = await getDict(lang)
  return {
    metadataBase: new URL(SITE),
    title: { default: `FreePrep. ${d.tagline}`, template: '%s | FreePrep' },
    description: d['home.lead'],
    alternates: { languages: Object.fromEntries(LANGS.map((l) => [l, `/${l}`])) },
    openGraph: { title: 'FreePrep', description: d['home.lead'], type: 'website', locale: lang },
    twitter: { card: 'summary_large_image' },
  }
}

/** Sets the theme before the first paint, so a dark page does not flash white. */
const theme = `try{var t=localStorage.getItem('theme');if(t)document.documentElement.dataset.theme=t}catch(e){}`

export default async function Layout({ children, params }: P & { children: ReactNode }) {
  const { lang } = await params
  if (!isLang(lang)) notFound()
  return (
    <html lang={lang} dir={dirOf(lang)} suppressHydrationWarning>
      <head><script dangerouslySetInnerHTML={{ __html: theme }} /></head>
      <body><I18n lang={lang} dict={await getDict(lang)}><Boot />{children}</I18n></body>
    </html>
  )
}
