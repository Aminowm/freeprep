import { redirect } from 'next/navigation'
/** The account lives in the settings now. Old links still work. */
export default async function Page({ params }: { params: Promise<{ lang: string }> }) { redirect(`/${(await params).lang}/settings#account`) }
