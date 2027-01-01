import { getDict, isLang } from '@/i18n'
import { Settings } from '@/views/Settings'
export async function generateMetadata({ params }: { params: Promise<{ lang: string }> }) {
  const { lang } = await params
  return isLang(lang) ? { title: (await getDict(lang))['nav.settings'] } : {}
}
export default function Page() { return <Settings /> }
