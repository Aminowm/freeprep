'use client'
import { useEffect } from 'react'
import { useStore } from '@/lib/store'
import { startSync } from '@/lib/account'
import { useT } from './I18n'

/** Loads saved progress after hydration and starts syncing if accounts are connected. */
export function Boot() {
  const { lang } = useT()
  useEffect(() => {
    Promise.resolve(useStore.persist.rehydrate()).finally(() => useStore.setState({ hydrated: true }))
    return startSync()
  }, [])
  useEffect(() => { document.cookie = `lang=${lang};path=/;max-age=31536000;samesite=lax` }, [lang])
  return null
}
