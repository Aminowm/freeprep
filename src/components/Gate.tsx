'use client'
import { useEffect, useState, type ReactNode } from 'react'
import { accountsOn, useAccount } from '@/lib/account'
import { Plane } from './Icons'
import { Join } from './Join'
import { LangSelect } from './Shell'
import { L } from './I18n'

/** With accounts connected, the study pages open after signing in. If the account service does not answer, nobody is locked out. */
export function Gate({ children }: { children: ReactNode }) {
  const { user, checked, mail } = useAccount()
  const [late, setLate] = useState(false)
  const [open, setOpen] = useState(false)
  useEffect(() => { const i = setTimeout(() => setLate(true), 7000); return () => clearTimeout(i) }, [])
  useEffect(() => { if (checked && !user) setOpen(false) }, [checked, user])
  if (!accountsOn || user || open || (checked ? !mail : late)) return children
  if (!checked) return <div className="gate"><Plane /></div>
  return <div className="gate"><header className="between"><L href="/" className="brand"><Plane />FreePrep</L><LangSelect compact /></header><main className="airmail" id="main"><Join onDone={() => setOpen(true)} /></main></div>
}
