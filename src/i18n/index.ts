import en from './en.json'

export const LANGS = ['en', 'ru', 'kk', 'zh', 'es', 'ar', 'hi', 'fr', 'pt', 'ko'] as const
export type Lang = (typeof LANGS)[number]
export type Dict = typeof en
export type Key = keyof Dict

export const langName: Record<Lang, string> = {
  en: 'English', ru: 'Русский', kk: 'Қазақша', zh: '中文', es: 'Español', ar: 'العربية', hi: 'हिन्दी', fr: 'Français', pt: 'Português', ko: '한국어',
}
export const isLang = (s: string): s is Lang => (LANGS as readonly string[]).includes(s)
export const dirOf = (l: Lang) => (l === 'ar' ? 'rtl' : 'ltr')

const load: Record<Lang, () => Promise<{ default: Partial<Dict> }>> = {
  en: () => import('./en.json'), ru: () => import('./ru.json'), kk: () => import('./kk.json'), zh: () => import('./zh.json'), es: () => import('./es.json'),
  ar: () => import('./ar.json'), hi: () => import('./hi.json'), fr: () => import('./fr.json'), pt: () => import('./pt.json'), ko: () => import('./ko.json'),
}
export const getDict = async (l: Lang): Promise<Dict> => ({ ...en, ...(await load[l]()).default })

export function format(s: string, vars?: Record<string, string | number>) {
  return vars ? s.replace(/\{(\w+)\}/g, (m, k) => String(vars[k] ?? m)) : s
}
