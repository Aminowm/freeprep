import { createClient } from '@supabase/supabase-js'
import nodemailer from 'nodemailer'
import { isLang } from '@/i18n'

export const dynamic = 'force-dynamic'

/** Writes to the owner when a student signs up. The address comes from the checked session, never from the page. */
export async function POST(req: Request) {
  const url = process.env.NEXT_PUBLIC_SUPABASE_URL, key = process.env.NEXT_PUBLIC_SUPABASE_ANON_KEY
  const token = req.headers.get('authorization')?.replace(/^Bearer /, '')
  if (!url || !key || !token) return new Response(null, { status: 204 })
  const db = createClient(url, key, { global: { headers: { Authorization: `Bearer ${token}` } }, auth: { persistSession: false, autoRefreshToken: false } })
  const { data } = await db.auth.getUser(token)
  if (!data.user?.email) return new Response('unauthorized', { status: 401 })
  const body = (await req.json().catch(() => ({}))) as { lang?: unknown; grade?: unknown }
  const lang = typeof body.lang === 'string' && isLang(body.lang) ? body.lang : 'en'
  const grade = Number.isInteger(body.grade) && Number(body.grade) >= 1 && Number(body.grade) <= 13 ? Number(body.grade) : null
  // The table holds one row per student, so a second call stops here and sends nothing.
  const { error } = await db.from('signups').insert({ lang, grade })
  if (error) return new Response(null, { status: 204 })

  const { MAIL_USER, MAIL_PASS, OWNER_EMAIL, MAIL_HOST = 'smtp.gmail.com' } = process.env
  if (MAIL_USER && MAIL_PASS && OWNER_EMAIL) {
    try {
      await nodemailer.createTransport({ host: MAIL_HOST, port: 465, secure: true, auth: { user: MAIL_USER, pass: MAIL_PASS } }).sendMail({
        from: `FreePrep <${MAIL_USER}>`, to: OWNER_EMAIL, subject: 'FreePrep: новый ученик',
        text: `Почта: ${data.user.email}\nКласс: ${grade === null ? 'не указан' : grade > 12 ? 'школу уже окончил(а)' : grade}\nЯзык сайта: ${lang}\nВремя: ${new Date().toISOString()}`,
      })
    } catch { console.error('joined: the letter was not sent') }
  }
  return new Response(null, { status: 204 })
}
