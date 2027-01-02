// Sends the two letters of the site: the sign-in code to a student, and a note about a new student to the owner.
// Secrets of this function: MAIL_USER (the address that sends), MAIL_PASS (its app password),
// and, only if needed, OWNER_EMAIL (who gets the notes; the sending address by default) and MAIL_HOST (Gmail by default).
import { createClient } from 'npm:@supabase/supabase-js@2'
import nodemailer from 'npm:nodemailer@11.4.1'

const env = (k: string) => Deno.env.get(k)?.trim() || undefined
const SECRET = JSON.parse(env('SUPABASE_SECRET_KEYS') ?? '{}').default ?? env('SUPABASE_SERVICE_ROLE_KEY')!
const db = createClient(env('SUPABASE_URL')!, SECRET, { auth: { persistSession: false, autoRefreshToken: false } })

const headers = { 'access-control-allow-origin': '*', 'access-control-allow-headers': 'authorization, apikey, content-type, x-client-info', 'access-control-allow-methods': 'GET, POST, OPTIONS' }
const say = (x: object) => Response.json(x, { headers })

/** Subject, line above the code, line below it. */
const TEXT: Record<string, [string, string, string]> = {
  en: ['Your FreePrep code:', 'Your code to enter the site:', 'It works for one hour. If you did not ask for it, just delete this letter.'],
  ru: ['Код FreePrep:', 'Ваш код для входа на сайт:', 'Он действует один час. Если вы его не запрашивали, просто удалите это письмо.'],
  kk: ['FreePrep коды:', 'Сайтқа кіруге арналған кодыңыз:', 'Код бір сағат жарамды. Егер сіз оны сұрамаған болсаңыз, бұл хатты өшіріп тастаңыз.'],
  zh: ['FreePrep 验证码：', '你的登录验证码：', '一小时内有效。如果你没有请求验证码，删除这封邮件即可。'],
  es: ['Código de FreePrep:', 'Código para entrar en el sitio:', 'Vale durante una hora. Si no lo has pedido, borra este mensaje.'],
  ar: ['رمز FreePrep:', 'رمز الدخول إلى الموقع:', 'الرمز صالح لمدة ساعة. إذا لم تطلبه فاحذف هذه الرسالة.'],
  hi: ['FreePrep कोड:', 'साइट में प्रवेश के लिए आपका कोड:', 'यह एक घंटे तक काम करता है। अगर आपने इसे नहीं माँगा था, तो यह संदेश हटा दें।'],
  fr: ['Code FreePrep :', 'Votre code pour entrer sur le site :', 'Il est valable une heure. Si vous ne l’avez pas demandé, supprimez ce message.'],
  pt: ['Código do FreePrep:', 'Seu código para entrar no site:', 'Ele vale por uma hora. Se você não o pediu, apague esta mensagem.'],
  ko: ['FreePrep 코드:', '사이트 로그인 코드:', '한 시간 동안 사용할 수 있습니다. 요청하지 않으셨다면 이 메일을 삭제하세요.'],
}

/** Addresses are kept only as hashes, and the hash cannot be repeated without the key of this project. */
async function hash(x: string) {
  const key = await crypto.subtle.importKey('raw', new TextEncoder().encode(SECRET), { name: 'HMAC', hash: 'SHA-256' }, false, ['sign'])
  return [...new Uint8Array(await crypto.subtle.sign('HMAC', key, new TextEncoder().encode(x)))].map((b) => b.toString(16).padStart(2, '0')).join('')
}

/** Counts the letter and says whether it may go. Without an address it is a note to the owner. */
async function allowed(ip: string, to?: string) {
  const { data, error } = await db.rpc('take_letter', { p_to: to ? await hash(to) : null, p_ip: await hash(ip) })
  if (error) throw error
  return data === true
}

async function send(to: string, subject: string, text: string, html?: string) {
  const user = env('MAIL_USER')!
  // Google shows an app password in four groups; the spaces are not part of it.
  const mail = nodemailer.createTransport({ host: env('MAIL_HOST') ?? 'smtp.gmail.com', port: 465, secure: true, auth: { user, pass: env('MAIL_PASS')!.replace(/\s/g, '') } })
  await mail.sendMail({ from: { name: 'FreePrep', address: user }, to, subject, text, html })
}

Deno.serve(async (req) => {
  if (req.method === 'OPTIONS') return new Response(null, { status: 204, headers })
  const on = Boolean(env('MAIL_USER') && env('MAIL_PASS'))
  // The site asks this before it offers signing in. The database has to answer too.
  if (req.method === 'GET') return say({ on: on && !(await db.from('letters').select('id').limit(1)).error })
  if (!on) return say({ error: 'off' })
  const body = (await req.json().catch(() => null)) as { email?: unknown; lang?: unknown; grade?: unknown } | null
  const ip = req.headers.get('cf-connecting-ip') ?? req.headers.get('x-forwarded-for')?.split(',')[0].trim() ?? ''
  const lang = typeof body?.lang === 'string' && Object.hasOwn(TEXT, body.lang) ? body.lang : 'en'
  try {
    if (typeof body?.email === 'string') {
      const email = body.email.trim().toLowerCase()
      if (email.length > 200 || !/^[^\s@<>,;:"]+@[^\s@<>,;:"]+\.[^\s@<>,;:"]+$/.test(email)) return say({ error: 'error' })
      // First the limit, then the code: a flood of requests does not create accounts.
      if (!(await allowed(ip, email))) return say({ error: 'limit' })
      const { data, error } = await db.auth.admin.generateLink({ type: 'magiclink', email })
      if (error) throw error
      const code = data.properties.email_otp, [subject, above, below] = TEXT[lang]
      await send(email, `${subject} ${code}`, `${above} ${code}\n\n${below}`,
        `<div dir="${lang === 'ar' ? 'rtl' : 'ltr'}" style="font:16px/1.5 sans-serif"><p>${above}</p><p dir="ltr" style="font-size:32px;font-weight:bold;letter-spacing:6px;margin:16px 0">${code}</p><p>${below}</p></div>`)
      return say({ digits: code.length })
    }
    // A note about a new student. Who it is comes from the checked session, never from the page.
    const { data } = await db.auth.getUser(req.headers.get('authorization')?.replace(/^Bearer /i, '') ?? '')
    if (!data.user?.email) return say({ error: 'error' })
    const grade = Number.isInteger(body?.grade) && Number(body!.grade) >= 1 && Number(body!.grade) <= 13 ? Number(body!.grade) : null
    const { error } = await db.from('signups').insert({ user_id: data.user.id, lang, grade })
    if (error || !(await allowed(ip))) return say({})
    await send(env('OWNER_EMAIL') ?? env('MAIL_USER')!, 'FreePrep: новый ученик',
      `Почта: ${data.user.email}\nКласс: ${grade === null ? 'не указан' : grade > 12 ? 'школу уже окончил(а)' : grade}\nЯзык сайта: ${lang}\nВремя: ${new Date().toISOString()}`)
    return say({})
  } catch (e) {
    console.error('mail', (e as { code?: string }).code ?? (e as Error).message)
    return say({ error: 'error' })
  }
})
