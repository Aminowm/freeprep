import { notFound } from 'next/navigation'
import { byId, topicName, topicsOf } from '@/lib/catalog'
import { Topic } from '@/views/Topic'
type P = { params: Promise<{ lang: string; id: string; topic: string }> }
export async function generateMetadata({ params }: P) { const { id, topic } = await params; return { title: byId[id] ? `${topicName(byId[id], topic)}, ${byId[id].short}` : undefined } }
export default async function Page({ params }: P) {
  const { id, topic } = await params
  if (!byId[id] || !topicsOf(byId[id]).some((t) => t.id === topic)) notFound()
  return <Topic id={id} topic={topic} />
}
