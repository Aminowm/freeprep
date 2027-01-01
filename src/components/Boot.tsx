'use client'
import { useEffect } from 'react'
import { useStore } from '@/lib/store'
import { applyUi, useUi } from '@/lib/ui'
import { startSync } from '@/lib/account'
import { useT } from './I18n'

/** Loads saved progress after hydration and starts syncing if accounts are connected. */
export function Boot() {
  const { lang } = useT()
  useEffect(() => {
    Promise.resolve(useStore.persist.rehydrate()).finally(() => useStore.setState({ hydrated: true }))
    return startSync()
  }, [])
  useEffect(() => {
    // The first version kept the theme under its own name.
    const old = (() => { try { return localStorage.getItem('freeprep-ui') ? null : localStorage.getItem('theme') } catch { return null } })()
    Promise.resolve(useUi.persist.rehydrate()).finally(() => useUi.setState({ ready: true, ...(old === 'light' || old === 'dark' ? { theme: old } : {}) }))
    return useUi.subscribe((u) => applyUi(u))
  }, [])
  useEffect(() => { document.cookie = `lang=${lang};path=/;max-age=31536000;samesite=lax` }, [lang])
  return null
}
