'use client'
import type { SupabaseClient, User } from '@supabase/supabase-js'
import { create } from 'zustand'
import { emptyProgress, mergeProgress, snapshot, useStore, type Progress } from './store'

const url = process.env.NEXT_PUBLIC_SUPABASE_URL
const key = process.env.NEXT_PUBLIC_SUPABASE_ANON_KEY
export const accountsOn = Boolean(url && key)

type Account = { user: User | null; state: 'off' | 'idle' | 'saving' | 'saved' | 'error' }
export const useAccount = create<Account>(() => ({ user: null, state: accountsOn ? 'idle' : 'off' }))

let client: Promise<SupabaseClient> | null = null
const supabase = () => (client ??= import('@supabase/supabase-js').then((m) => m.createClient(url!, key!)))

export async function signIn(lang: string) {
  const s = await supabase()
  return s.auth.signInWithOAuth({ provider: 'google', options: { redirectTo: `${location.origin}/${lang}/account` } })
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
      useAccount.setState({ user })
      if (user && user.id !== before?.id) { ready = false; setTimeout(() => void sync(), 0) }
      if (!user) { ready = false; clearTimeout(timer); useAccount.setState({ state: 'idle' }) }
    })
    stopAuth = () => data.subscription.unsubscribe()
  })
  return () => { clearTimeout(timer); window.removeEventListener('online', later); stopStore(); stopAuth() }
}

/** Removes the saved copy from the account. The local copy is cleared by the page. */
export async function wipeAccount() {
  const { user } = useAccount.getState()
  if (user) await (await supabase()).from('user_state').delete().eq('user_id', user.id)
}
