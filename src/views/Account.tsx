'use client'
import { useRef, useState } from 'react'
import { useT } from '@/components/I18n'
import { Head } from '@/components/Shell'
import { accountsOn, signIn, signOut, useAccount, wipeAccount } from '@/lib/account'
import { emptyProgress, mergeProgress, snapshot, useStore, type Progress } from '@/lib/store'

export function Account() {
  const { t, lang } = useT()
  const { user, state } = useAccount()
  const { replace, reset } = useStore()
  const file = useRef<HTMLInputElement>(null)
  const ask = useRef<HTMLDialogElement>(null)
  const [note, setNote] = useState<{ text: string; bad?: boolean } | null>(null)
  const save = () => {
    const a = document.createElement('a')
    a.href = URL.createObjectURL(new Blob([JSON.stringify({ app: 'freeprep', version: 1, ...snapshot() }, null, 1)], { type: 'application/json' }))
    a.download = 'freeprep.json'
    a.click()
    setTimeout(() => URL.revokeObjectURL(a.href), 1000)
  }
  const load = async (f: File | undefined) => {
    if (!f) return
    try {
      const x = JSON.parse(await f.text()) as Progress & { app?: string }
      if (x.app !== 'freeprep' || !Array.isArray(x.courses) || !Array.isArray(x.mocks) || typeof x.stats !== 'object') throw new Error('format')
      const { app: _app, ...rest } = x
      void _app
      replace({ ...mergeProgress(snapshot(), { ...emptyProgress, ...rest }), at: Date.now() })
      setNote({ text: t('acc.imported') })
    } catch { setNote({ text: t('acc.importBad'), bad: true }) }
  }
  return (
    <>
      <Head title={t('acc.title')} lead={accountsOn ? t('acc.local') : t('acc.off')} />
      <div className="stack" style={{ gap: '1.5rem', maxWidth: '44rem' }}>
        {accountsOn && (user ? <div className="between"><div><p style={{ fontWeight: 650 }}>{t('acc.signedIn', { name: user.user_metadata?.name ?? user.email ?? '' })}</p><p className="small muted" role="status">{state === 'saving' ? t('acc.syncing') : state === 'error' ? t('acc.syncError') : state === 'saved' ? t('acc.synced') : ''}</p></div><button type="button" className="btn line" onClick={() => void signOut()}>{t('acc.signOut')}</button></div>
          : <div><button type="button" className="btn big" onClick={() => void signIn(lang).then((r) => r.error && setNote({ text: t('loadError'), bad: true }))}>{t('acc.google')}</button></div>)}
        <div className="row"><button type="button" className="btn line" onClick={save}>{t('acc.export')}</button><button type="button" className="btn line" onClick={() => file.current?.click()}>{t('acc.import')}</button>
          <input ref={file} type="file" accept="application/json,.json" hidden onChange={(e) => { void load(e.target.files?.[0]); e.target.value = '' }} />
          <button type="button" className="btn quiet" style={{ color: 'var(--bad)' }} onClick={() => ask.current?.showModal()}>{t('acc.delete')}</button></div>
        {note && <p className={`toast ${note.bad ? 'bad' : ''}`} role="status">{note.text}</p>}
        <p className="muted">{t('acc.privacy')}</p>
      </div>
      <dialog ref={ask} className="sheet" aria-labelledby="del"><div className="stack"><h2 id="del">{t('acc.deleteAsk')}</h2><div className="row">
        <button type="button" className="btn" onClick={() => { void wipeAccount(); reset(); ask.current?.close(); setNote({ text: t('acc.deleted') }) }}>{t('acc.delete')}</button><button type="button" className="btn line" onClick={() => ask.current?.close()}>{t('cancel')}</button></div></div></dialog>
    </>
  )
}
