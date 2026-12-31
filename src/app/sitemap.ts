import type { MetadataRoute } from 'next'
import { LANGS } from '@/i18n'
import { catalog as exams } from '@/lib/catalog'
import { SITE } from '@/lib/site'

/** Pages that make sense in search: the start page, lists and courses, each with its translations. */
export default function sitemap(): MetadataRoute.Sitemap {
  const paths = ['', '/courses', '/library', '/bank', '/mock', '/career', ...exams.map((e) => `/course/${e.id}`)]
  return paths.map((path) => ({
    url: `${SITE}/en${path}`,
    alternates: { languages: Object.fromEntries(LANGS.map((l) => [l, `${SITE}/${l}${path}`])) },
  }))
}
