'use client'
import { useRef } from 'react'
import { L, useT } from '@/components/I18n'
import { Head } from '@/components/Shell'
import { Stamp } from '@/components/Stamp'
import { Icon } from '@/components/Icons'
import { LevelMark } from '@/components/Level'
import { SwapDialog } from './Courses'
import { dirIdOf } from '@/lib/catalog'
import { useExams } from '@/lib/exams'
import { useStore } from '@/lib/store'
import { courseProgress, nextStep } from '@/lib/progress'
import { linksFor } from '@/lib/library'
import { Links } from '@/components/Links'

export function Course({ id }: { id: string }) {
  const { t, lang } = useT()
  const s = useStore()
  const { ex } = useExams()
  const e = ex[id]
  const dlg = useRef<HTMLDialogElement>(null)
  const p = courseProgress(e, s)
  const step = nextStep(e, s)
  const mine = s.courses.includes(id)
  const links = linksFor(e, lang)
  const total = e.parts?.reduce((a, m) => ({ q: a.q + m.n, m: a.m + m.minutes }), { q: 0, m: 0 })
  return (
    <>
      <div style={{ display: 'grid', gridTemplateColumns: 'minmax(0,1fr) auto', gap: '1.25rem', alignItems: 'start' }}>
        <Head title={<span lang={e.lang}>{e.title}</span>}>
          {e.minutes && e.questions ? <p>{t('course.format')}: {t('course.formatText', { q: e.questions, m: e.minutes })}</p> : null}
          <div className="row" style={{ marginTop: '0.5rem' }}>
            {step && <L className="btn go" href={`/course/${id}/${step.topic.id}`}>{p.value ? t('continue') : t('start')}</L>}
            <button type="button" className="btn line" aria-pressed={mine} onClick={() => { if (!s.toggleCourse(id)) dlg.current?.showModal() }}>{mine ? <><Icon name="check" />{t('course.inMine')}</> : t('course.add')}</button>
          </div>
        </Head>
        <Stamp exam={e} value={p.value} width="clamp(5rem, 14vw, 7.5rem)" />
      </div>
      {total && (
        <section className="airmail" style={{ marginBlock: '0.5rem 1rem' }}>
          <div className="between"><div><h2>{t('course.mocks', { n: e.levels!.length })}</h2><p style={{ marginTop: '0.4rem' }}>{t('course.mockText', { q: total.q, m: total.m })}</p></div><L className="btn" href={`/mock?dir=${dirIdOf(id)}`}>{t('course.takeMock')}</L></div>
        </section>
      )}
      <section className="sect" aria-labelledby="topics">
        <div><h2 id="topics">{t('course.topics')}</h2>{e.deep && <p className="muted small" style={{ marginTop: '0.35rem' }}>{t('course.topicsDone', { a: p.done, b: p.topics.length })}. {t('level.how')}</p>}</div>
        {e.units.map((u, i) => (
          <div key={i} style={{ marginTop: '0.75rem' }}>
            <h3 lang={e.lang} style={{ marginBottom: '0.5rem' }}>{u.name}</h3>
            <ul className="list">{u.topics.map((name, j) => {
              const k = p.topics.findIndex((x) => x.id === `${i + 1}.${j + 1}`)
              return <li key={j}><L className="item" style={{ gridTemplateColumns: 'minmax(0,1fr) auto' }} href={`/course/${id}/${i + 1}.${j + 1}`}><span><span lang={e.lang}>{name}</span>{e.bank?.[`${i + 1}.${j + 1}`] ? <span className="small muted" style={{ display: 'block' }}>{t('questions', { n: e.bank[`${i + 1}.${j + 1}`] })}</span> : null}</span>{e.deep ? <LevelMark level={p.levels[k]} /> : p.levels[k] ? <span className="small" style={{ color: 'var(--good)' }}><Icon name="check" /><span className="vh">{t('topic.done')}</span></span> : null}</L></li>
            })}</ul>
          </div>
        ))}
      </section>
      <section className="sect" aria-labelledby="official">
        <div className="between"><h2 id="official">{t('course.official')}</h2><L className="btn line" href={`/results?add=${id}`}>{t('course.enterScore')}</L></div>
        <p className="muted" style={{ maxWidth: '62ch' }}>{t('course.officialText')}</p>
        <Links items={links} />
      </section>
      <SwapDialog dlg={dlg} into={dirIdOf(id)} />
    </>
  )
}
