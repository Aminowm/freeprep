import { getDict, isLang } from '@/i18n'
import { Account } from '@/views/Account'
export async function generateMetadata({ params }: { params: Promise<{ lang: string }> }) {
  const { lang } = await params
  return isLang(lang) ? { title: (await getDict(lang))['nav.account'] } : {}
}
export default function Page() { return <Account /> }
