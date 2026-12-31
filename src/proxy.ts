import { NextResponse, type NextRequest } from 'next/server'
import { LANGS, isLang } from './i18n'

/** Sends "/learn" to "/ru/learn": the saved choice first, then the browser language. */
export function proxy(req: NextRequest) {
  const { pathname } = req.nextUrl
  if (isLang(pathname.split('/')[1] ?? '')) return NextResponse.next()
  const saved = req.cookies.get('lang')?.value ?? ''
  const asked = (req.headers.get('accept-language') ?? '')
    .split(',')
    .map((p) => { const [tag, q] = p.trim().split(';q='); return { l: tag.slice(0, 2).toLowerCase(), q: q ? Number(q) : 1 } })
    .sort((a, b) => b.q - a.q)
    .find((x) => (LANGS as readonly string[]).includes(x.l))?.l
  const url = req.nextUrl.clone()
  url.pathname = `/${isLang(saved) ? saved : (asked ?? 'en')}${pathname === '/' ? '' : pathname}`
  return NextResponse.redirect(url)
}
export const config = { matcher: ['/((?!api|_next|data|.*\\..*).*)'] }
