import { Suspense } from 'react'
import { getDict, isLang } from '@/i18n'
import { Results } from '@/views/Results'
export async function generateMetadata({ params }: { params: Promise<{ lang: string }> }) {
  const { lang } = await params
  return isLang(lang) ? { title: (await getDict(lang))['nav.results'] } : {}
}
export default function Page() { return <Suspense><Results /></Suspense> }
