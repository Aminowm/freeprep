import { notFound } from 'next/navigation'
import { BUNDLES, byId, trackName } from '@/lib/catalog'
import { MockRun } from '@/views/MockRun'
type P = { params: Promise<{ lang: string; id: string }> }
export async function generateMetadata({ params }: P) { const at = where((await params).id); return { title: byId[at]?.title ?? trackName[at] } }
/** "sat-math.3" is mock 3 of a course, "SAT.3" is a full exam. */
const where = (id: string) => id.replace(/\.\d+$/, '')
export default async function Page({ params }: P) {
  const { id } = await params
  if (!/\.\d+$/.test(id) || !(byId[where(id)]?.levels || BUNDLES[where(id)])) notFound()
  return <MockRun id={id} />
}
