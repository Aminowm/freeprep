import { Suspense } from 'react'
import { getDict, isLang } from '@/i18n'
import { Advisor } from '@/views/Advisor'
export async function generateMetadata({ params }: { params: Promise<{ lang: string }> }) {
  const { lang } = await params
  return isLang(lang) ? { title: (await getDict(lang))['nav.advisor'] } : {}
}
export default function Page() { return <Suspense><Advisor /></Suspense> }
