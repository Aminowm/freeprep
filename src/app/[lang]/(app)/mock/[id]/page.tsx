import { notFound } from 'next/navigation'
import { byId } from '@/lib/catalog'
import { MockRun } from '@/views/MockRun'
type P = { params: Promise<{ lang: string; id: string }> }
export async function generateMetadata({ params }: P) { return { title: byId[(await params).id]?.title } }
export default async function Page({ params }: P) {
  const { id } = await params
  if (!byId[id]?.mock) notFound()
  return <MockRun id={id} />
}
