'use client'
import { L, useT } from '@/components/I18n'
export default function NotFound() {
  const { t } = useT()
  return <main className="main"><div className="empty"><h1>{t('notFound')}</h1><p>{t('notFoundText')}</p><L className="btn" href="/learn">{t('goHome')}</L></div></main>
}
