import { getDict, isLang } from '@/i18n'
import { Learn } from '@/views/Learn'
export async function generateMetadata({ params }: { params: Promise<{ lang: string }> }) {
  const { lang } = await params
  return isLang(lang) ? { title: (await getDict(lang))['nav.learn'] } : {}
}
export default function Page() { return <Learn /> }
