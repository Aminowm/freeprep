import { getDict, isLang } from '@/i18n'
import { Courses } from '@/views/Courses'
export async function generateMetadata({ params }: { params: Promise<{ lang: string }> }) {
  const { lang } = await params
  return isLang(lang) ? { title: (await getDict(lang))['nav.courses'] } : {}
}
export default function Page() { return <Courses /> }
