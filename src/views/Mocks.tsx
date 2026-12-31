'use client'
import { L, useT } from '@/components/I18n'
import { Head } from '@/components/Shell'
import { Stamp } from '@/components/Stamp'
import { Links } from './Course'
import { byId, deepIds, trackName } from '@/lib/catalog'
import { resources } from '@/lib/library'
import { useStore } from '@/lib/store'

export function Mocks() {
  const { t } = useT()
  const s = useStore()
  const mine = (id: string) => (s.courses.includes(id) ? 0 : 1)
  const own = [...deepIds].sort((a, b) => mine(a) - mine(b))
  const tracks = [...new Set([...s.courses.map((c) => byId[c]?.track), 'SAT', 'IELTS', 'TOPIK', 'CSCA', 'ENT', 'AP', 'ACT', 'TOEFL', 'DET', 'HSK', 'JLPT', 'UK', 'DE', 'FR', 'IT'])].filter(Boolean)
  return (
    <>
      <Head title={t('mock.title')} lead={t('mock.lead')} />
      <section aria-labelledby="own"><h2 id="own" style={{ marginBottom: '0.75rem' }}>{t('mock.own')}</h2>
        <ul className="list">{own.map((id) => {
          const e = byId[id]
          const sum = e.mock!.reduce((a, m) => ({ q: a.q + m.n, m: a.m + m.minutes }), { q: 0, m: 0 })
          const last = s.mocks.filter((m) => m.course === id && m.topics).at(-1)
          return <li key={id}><div className="item" style={{ gridTemplateColumns: '3.4rem minmax(0,1fr) auto' }}>
            <Stamp exam={e} width="3.4rem" />
            <span><span lang={e.lang} style={{ fontWeight: 600 }}>{e.title}</span><br /><span className="small muted">{t('questions', { n: sum.q })}, {t('minutes', { n: sum.m })}{last ? <><br />{t('mock.last', { s: `${last.score}/${last.max}` })}</> : null}</span></span>
            <L className="btn line" href={`/mock/${id}`}>{t('start')}<span className="vh"> {e.title}</span></L></div></li>
        })}</ul></section>
      <section className="sect" aria-labelledby="official"><div className="between"><h2 id="official">{t('mock.official')}</h2><L className="btn line" href="/results?add=1">{t('course.enterScore')}</L></div>
        <p className="muted" style={{ maxWidth: '62ch' }}>{t('course.officialText')}</p>
        {tracks.map((x) => {
          const items = resources.filter((r) => r.type === 'official' && (r.for.includes(x) || r.for.some((f) => byId[f]?.track === x)))
          return items.length > 0 && <details key={x} open={s.courses.some((c) => byId[c]?.track === x)}><summary style={{ cursor: 'pointer', padding: '0.6rem 0', font: '700 1.35rem/1.2 var(--display)' }}>{trackName[x]} <span className="muted num">{items.length}</span></summary><Links items={items} /></details>
        })}
      </section>
    </>
  )
}
