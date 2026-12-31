'use client'
import Link from 'next/link'
import { createContext, useContext, useMemo, type ComponentProps, type ReactNode } from 'react'
import { format, type Dict, type Key, type Lang } from '@/i18n'

type Ctx = { lang: Lang; t: (k: Key, vars?: Record<string, string | number>) => string; n: (v: number) => string; date: (d: number | string | Date, o?: Intl.DateTimeFormatOptions) => string; list: (...parts: (string | undefined | false)[]) => string; langName: (code: string) => string }
const C = createContext<Ctx | null>(null)

/** Arabic and Chinese have their own comma. */
const COMMA: Partial<Record<Lang, string>> = { ar: '، ', zh: '，' }

/** Browsers ship no Kazakh dates and language names. */
const KK_MONTHS = ['қаңтар', 'ақпан', 'наурыз', 'сәуір', 'мамыр', 'маусым', 'шілде', 'тамыз', 'қыркүйек', 'қазан', 'қараша', 'желтоқсан']
const KK_DAYS = ['жексенбі', 'дүйсенбі', 'сейсенбі', 'сәрсенбі', 'бейсенбі', 'жұма', 'сенбі']
const KK_DAYS_NARROW = ['Жс', 'Дс', 'Сс', 'Ср', 'Бс', 'Жм', 'Сн']
const kkDate = (d: Date, o: Intl.DateTimeFormatOptions) => [
  o.weekday && (o.weekday === 'narrow' ? KK_DAYS_NARROW : KK_DAYS)[d.getDay()],
  [o.year && `${d.getFullYear()} ж.`, [o.day && d.getDate(), o.month && (o.month === 'short' ? `${KK_MONTHS[d.getMonth()].slice(0, 3)}.` : KK_MONTHS[d.getMonth()])].filter(Boolean).join('\u00a0')].filter(Boolean).join(' '),
].filter(Boolean).join(', ')

const KK: Record<string, string> = { ar: 'араб тілі', de: 'неміс тілі', en: 'ағылшын тілі', es: 'испан тілі', fr: 'француз тілі', hi: 'хинди тілі', it: 'итальян тілі', ja: 'жапон тілі', kk: 'қазақ тілі', ko: 'корей тілі', la: 'латын тілі', pt: 'португал тілі', ru: 'орыс тілі', zh: 'қытай тілі' }

export function I18n({ lang, dict, children }: { lang: Lang; dict: Dict; children: ReactNode }) {
  const v = useMemo<Ctx>(() => {
    const names = new Intl.DisplayNames(lang, { type: 'language' })
    const nf = new Intl.NumberFormat(lang === 'ar' ? 'ar-u-nu-latn' : lang === 'kk' ? 'ru' : lang)
    return {
      lang,
      t: (k, vars) => format(dict[k] ?? k, vars),
      n: (x) => nf.format(x),
      date: (d, o = { day: 'numeric', month: 'long', year: 'numeric' }) => {
        const at = typeof d === 'string' ? new Date(`${d}T00:00:00`) : new Date(d)
        return lang === 'kk' ? kkDate(at, o) : new Intl.DateTimeFormat(lang === 'ar' ? 'ar-u-nu-latn' : lang, o).format(at)
      },
      langName: (code) => (lang === 'kk' && KK[code]) || names.of(code) || code,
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
