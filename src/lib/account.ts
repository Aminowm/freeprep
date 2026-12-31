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
export async function signOut() {
  await push()
  await (await supabase()).auth.signOut()
}

async function pull(user: User) {
  const s = await supabase()
  const { data, error } = await s.from('user_state').select('data').eq('user_id', user.id).maybeSingle()
  if (error) return useAccount.setState({ state: 'error' })
  if (data?.data) useStore.getState().replace(mergeProgress({ ...emptyProgress, ...(data.data as Progress) }, snapshot()))
  await push()
}
async function push() {
  const { user } = useAccount.getState()
  if (!user) return
  useAccount.setState({ state: 'saving' })
  const { error } = await (await supabase()).from('user_state').upsert({ user_id: user.id, data: snapshot(), updated_at: new Date().toISOString() })
  useAccount.setState({ state: error ? 'error' : 'saved' })
}

export function startSync() {
  if (!accountsOn) return
  let timer: ReturnType<typeof setTimeout>
  let ready = false
  let stopAuth = () => {}
  const stopStore = useStore.subscribe((a, b) => {
    if (!ready || a.at === b.at) return
    clearTimeout(timer)
    timer = setTimeout(() => void push(), 2500)
  })
  void supabase().then((s) => {
    const { data } = s.auth.onAuthStateChange((_e, session) => {
      const user = session?.user ?? null
      const before = useAccount.getState().user
      useAccount.setState({ user })
      if (user && user.id !== before?.id) setTimeout(() => void pull(user).then(() => { ready = true }), 0)
      if (!user) { ready = false; useAccount.setState({ state: 'idle' }) }
    })
    stopAuth = () => data.subscription.unsubscribe()
  })
  return () => { clearTimeout(timer); stopStore(); stopAuth() }
}

/** Removes the saved copy from the account. The local copy is cleared by the page. */
export async function wipeAccount() {
  const { user } = useAccount.getState()
  if (user) await (await supabase()).from('user_state').delete().eq('user_id', user.id)
}
