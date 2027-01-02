'use client'
import type { SupabaseClient, User } from '@supabase/supabase-js'
import { create } from 'zustand'
import { emptyProgress, mergeProgress, snapshot, useStore, type Progress } from './store'

const url = process.env.NEXT_PUBLIC_SUPABASE_URL
const key = process.env.NEXT_PUBLIC_SUPABASE_ANON_KEY
export const accountsOn = Boolean(url && key)
/** The Google button needs its own setup in Supabase, so it has its own switch. */
export const googleOn = accountsOn && process.env.NEXT_PUBLIC_GOOGLE_LOGIN === '1'

type Account = { user: User | null; state: 'off' | 'idle' | 'saving' | 'saved' | 'error'
  /** True once it is known whether somebody is signed in and, if not, whether signing in works now. */
  checked: boolean
  /** The service can send codes. Without it the site works as if there were no accounts. */
  mail: boolean
}
export const useAccount = create<Account>(() => ({ user: null, state: accountsOn ? 'idle' : 'off', checked: !accountsOn, mail: false }))
/** Signing in is offered only while it works, so nobody is locked out by a paused database or a wrong mail password. */
export const useSignIn = () => useAccount((s) => Boolean(s.user) || s.mail)

let client: Promise<SupabaseClient> | null = null
const supabase = () => (client ??= import('@supabase/supabase-js').then((m) => m.createClient(url!, key!)))

export async function signIn(lang: string) {
  const s = await supabase()
  return s.auth.signInWithOAuth({ provider: 'google', options: { redirectTo: `${location.origin}/${lang}?join` } })
}
/** Whether a code can be sent at the moment. */
const mailWorks = () => fetch(`${url}/functions/v1/mail`, { headers: { apikey: key! }, signal: AbortSignal.timeout(6000) }).then((r) => r.json()).then((x) => x.on === true).catch(() => false)
/** Asks the function "mail" for a letter with a code. A new address gets an account, a known one just signs in. Gives the length of the code. */
export async function sendCode(email: string, lang: string): Promise<{ digits?: number; error?: string }> {
  const { data, error } = await (await supabase()).functions.invoke('mail', { body: { email, lang } })
  return error ? { error: 'error' } : data
}
export async function checkCode(email: string, token: string) {
  const { data, error } = await (await supabase()).auth.verifyOtp({ email, token, type: 'email' })
  return error || !data.user ? 'bad' : null
}
/** Tells the owner of the site about a new student. The function checks the session and does it once per account. */
export async function announce(lang: string) {
  if (accountsOn && useAccount.getState().user) await (await supabase()).functions.invoke('mail', { body: { lang, grade: useStore.getState().profile?.grade ?? null } }).catch(() => {})
}
/** The progress stays in the account. The copy in this browser goes, so the next person here starts clean. */
export async function signOut() {
  const saved = await push()
  await (await supabase()).auth.signOut()
  if (saved) { useStore.getState().replace(emptyProgress); localStorage.removeItem(OWNER) }
}

/** Whose progress is in this browser. */
const OWNER = 'freeprep-owner'
/** Time of the last change already seen in the account. A later one came from another device. */
let synced = 0

async function read(user: User): Promise<Progress | null> {
  const { data, error } = await (await supabase()).from('user_state').select('data').eq('user_id', user.id).maybeSingle()
  if (error) throw error
  return data ? { ...emptyProgress, ...(data.data as Progress) } : null
}

/** First load after signing in. Until it succeeds nothing is written to the account. */
async function pull(user: User) {
  try {
    const saved = await read(user)
    const owner = localStorage.getItem(OWNER)
    const other = owner !== null && owner !== user.id
    if (other) useStore.getState().replace(saved ?? emptyProgress)
    else if (saved) useStore.getState().replace(mergeProgress(saved, snapshot()))
    localStorage.setItem(OWNER, user.id)
    synced = saved?.at ?? 0
    return await push()
  } catch {
    useAccount.setState({ state: 'error' })
    return false
  }
}

async function push() {
  const { user } = useAccount.getState()
  if (!user) return false
  useAccount.setState({ state: 'saving' })
  try {
    const saved = await read(user)
    if (saved && saved.at > synced) useStore.getState().replace(mergeProgress(saved, snapshot()))
    const now = snapshot()
    const { error } = await (await supabase()).from('user_state').upsert({ user_id: user.id, data: now, updated_at: new Date().toISOString() })
    if (error) throw error
    synced = now.at
    useAccount.setState({ state: 'saved' })
    return true
  } catch {
    useAccount.setState({ state: 'error' })
    return false
  }
}

export function startSync() {
  if (!accountsOn) return
  let timer: ReturnType<typeof setTimeout>
  let ready = false
  let stopAuth = () => {}
  const later = () => {
    clearTimeout(timer)
    timer = setTimeout(() => void sync(), 2500)
  }
  const sync = async () => {
    const { user } = useAccount.getState()
    if (user) ready = ready ? (await push(), true) : await pull(user)
  }
  const stopStore = useStore.subscribe((a, b) => {
    if (a.at > synced && a.at !== b.at && useAccount.getState().user) later()
  })
  window.addEventListener('online', later)
  void supabase().then((s) => {
    const { data } = s.auth.onAuthStateChange((_e, session) => {
      const user = session?.user ?? null
      const before = useAccount.getState().user
      useAccount.setState(user ? { user, checked: true, mail: true } : { user })
      if (!user) void mailWorks().then((mail) => useAccount.setState({ mail, checked: true }))
      if (user && user.id !== before?.id) { ready = false; setTimeout(() => void sync(), 0) }
      if (!user) { ready = false; clearTimeout(timer); useAccount.setState({ state: 'idle' }) }
    })
    stopAuth = () => data.subscription.unsubscribe()
  })
  return () => { clearTimeout(timer); window.removeEventListener('online', later); stopStore(); stopAuth() }
}

/** Deletes the account with everything in it. The local copy is cleared by the page. */
export async function wipeAccount() {
  if (!useAccount.getState().user) return true
  const s = await supabase()
  const { error } = await s.rpc('delete_me')
  if (error) return false
  await s.auth.signOut({ scope: 'local' })
  localStorage.removeItem(OWNER)
  return true
}
