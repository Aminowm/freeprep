import { notFound } from 'next/navigation'
import { byId } from '@/lib/catalog'
import { Course } from '@/views/Course'
type P = { params: Promise<{ lang: string; id: string }> }
export async function generateMetadata({ params }: P) { return { title: byId[(await params).id]?.title } }
export default async function Page({ params }: P) {
  const { id } = await params
  if (!byId[id]) notFound()
  return <Course id={id} />
}
