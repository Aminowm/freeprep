import { Suspense } from 'react'
import { getDict, isLang } from '@/i18n'
import { Bank } from '@/views/Bank'
export async function generateMetadata({ params }: { params: Promise<{ lang: string }> }) {
  const { lang } = await params
  return isLang(lang) ? { title: (await getDict(lang))['nav.bank'] } : {}
}
export default function Page() { return <Suspense><Bank /></Suspense> }
