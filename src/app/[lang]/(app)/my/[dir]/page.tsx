import { notFound } from 'next/navigation'
import { byId, isDir, trackName } from '@/lib/catalog'
import { My } from '@/views/My'
type P = { params: Promise<{ dir: string }> }
export async function generateMetadata({ params }: P) { const { dir } = await params; return { title: byId[dir]?.title ?? trackName[dir] } }
export default async function Page({ params }: P) {
  const { dir } = await params
  if (!isDir(dir)) notFound()
  return <My id={dir} />
}
