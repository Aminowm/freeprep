'use client'
import Link from 'next/link'
import { createContext, useContext, useMemo, type ComponentProps, type ReactNode } from 'react'
import { format, type Dict, type Key, type Lang } from '@/i18n'

type Ctx = { lang: Lang; t: (k: Key, vars?: Record<string, string | number>) => string; n: (v: number) => string; date: (d: number | string | Date, o?: Intl.DateTimeFormatOptions) => string; list: (...parts: (string | undefined | false)[]) => string }
const C = createContext<Ctx | null>(null)

/** Arabic and Chinese have their own comma. */
const COMMA: Partial<Record<Lang, string>> = { ar: '، ', zh: '，' }

export function I18n({ lang, dict, children }: { lang: Lang; dict: Dict; children: ReactNode }) {
  const v = useMemo<Ctx>(() => {
    const nf = new Intl.NumberFormat(lang === 'ar' ? 'ar-u-nu-latn' : lang)
    return {
      lang,
      t: (k, vars) => format(dict[k] ?? k, vars),
      n: (x) => nf.format(x),
      date: (d, o = { day: 'numeric', month: 'long', year: 'numeric' }) => new Intl.DateTimeFormat(lang === 'ar' ? 'ar-u-nu-latn' : lang, o).format(typeof d === 'string' ? new Date(`${d}T00:00:00`) : new Date(d)),
      list: (...parts) => parts.filter(Boolean).join(COMMA[lang] ?? ', '),
    }
  }, [lang, dict])
  return <C.Provider value={v}>{children}</C.Provider>
}
export function useT() {
  const v = useContext(C)
  if (!v) throw new Error('I18n provider is missing')
  return v
}
/** Link that keeps the language: <L href="/learn"> becomes /ru/learn. */
export function L({ href, ...p }: Omit<ComponentProps<typeof Link>, 'href'> & { href: string }) {
  const { lang } = useT()
  return <Link href={`/${lang}${href === '/' ? '' : href}`} {...p} />
}
