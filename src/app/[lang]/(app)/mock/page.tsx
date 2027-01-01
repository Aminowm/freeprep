import { Suspense } from 'react'
import { getDict, isLang } from '@/i18n'
import { Mocks } from '@/views/Mocks'
export async function generateMetadata({ params }: { params: Promise<{ lang: string }> }) {
  const { lang } = await params
  return isLang(lang) ? { title: (await getDict(lang))['nav.mock'] } : {}
}
export default function Page() { return <Suspense><Mocks /></Suspense> }
