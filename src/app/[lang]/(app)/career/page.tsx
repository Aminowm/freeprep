import { Suspense } from 'react'
import { getDict, isLang } from '@/i18n'
import { Career } from '@/views/Career'
export async function generateMetadata({ params }: { params: Promise<{ lang: string }> }) {
  const { lang } = await params
  return isLang(lang) ? { title: (await getDict(lang))['nav.career'] } : {}
}
export default function Page() { return <Suspense><Career /></Suspense> }
