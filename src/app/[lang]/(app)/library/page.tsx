import { getDict, isLang } from '@/i18n'
import { Library } from '@/views/Library'
export async function generateMetadata({ params }: { params: Promise<{ lang: string }> }) {
  const { lang } = await params
  return isLang(lang) ? { title: (await getDict(lang))['nav.library'] } : {}
}
export default function Page() { return <Library /> }
