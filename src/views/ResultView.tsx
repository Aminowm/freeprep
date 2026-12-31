'use client'
import { useState } from 'react'
import { L, useT } from '@/components/I18n'
import { Head, LoadState } from '@/components/Shell'
import { Stamp } from '@/components/Stamp'
import { Rich, inline } from '@/components/Rich'
import { PassageView, answerText, keyText } from '@/components/Question'
import { byId, topicName } from '@/lib/catalog'
import { ieltsBand, isRight } from '@/lib/grade'
import { useStore } from '@/lib/store'
import type { Answer } from '@/lib/types'
import { useCourse } from '@/lib/useCourse'

export function ResultView({ id }: { id: string }) {
  const { t, date, lang, list: join } = useT()
  const { mocks, hydrated } = useStore()
  const m = mocks.find((x) => x.id === id)
  const [wrongOnly, setWrongOnly] = useState(true)
  const { data, error, retry } = useCourse(m?.answers ? m.course : null)
  if (!m || !byId[m.course]) return hydrated ? <div className="empty"><h1>{t('notFound')}</h1><L className="btn" href="/results">{t('results.title')}</L></div> : <p className="muted">{t('loading')}</p>
  const e = byId[m.course]
  const topics = Object.entries(m.topics ?? {}).map(([k, [a, b]]) => ({ k, a, b, p: a / b })).sort((x, y) => x.p - y.p || y.b - x.b)
  const mins = Math.max(1, Math.round((m.secs ?? 0) / 60))
  const items = data ? data.mock.flatMap((x) => x.ids).map((x) => data.items.find((q) => q.id === x)!).filter(Boolean) : []
  const list = items.map((q, i) => ({ q, i, a: m.answers?.[q.id] as Answer | undefined })).filter(({ q, a }) => !wrongOnly || !isRight(q, a))
  const note = e.id === 'ielts' ? t('results.bandNote', { n: ieltsBand(m.score) }) : e.track === 'SAT' || e.track === 'AP' ? t('results.rawNote') : null
  return (
    <>
      <nav className="small" style={{ marginBottom: '0.75rem' }}><L href="/results">{t('results.title')}</L></nav>
      <div style={{ display: 'grid', gridTemplateColumns: 'minmax(0,1fr) auto', gap: '1.25rem', alignItems: 'start' }}>
        <Head title={<span lang={e.lang}>{e.title}</span>}>
          <p className="num" style={{ font: '800 clamp(3.5rem, 12vw, 6rem)/0.95 var(--display)', color: 'var(--ink)' }}>{m.score}<span className="muted" style={{ fontSize: '0.5em' }}>/{m.max}</span></p>
          <p>{join(date(m.at), t('minutes', { n: mins }))}</p>{note && <p className="small">{note}</p>}
        </Head>
        <Stamp exam={e} mark={`${m.score}`} width="clamp(6rem, 18vw, 9rem)" />
      </div>
      <section className="sect" aria-labelledby="bt"><h2 id="bt">{t('results.byTopic')}</h2>
        <ul className="list">{topics.map((x) => <li key={x.k}><div className="item" style={{ gridTemplateColumns: 'minmax(0,1fr) auto' }}>
          <span lang={e.lang}>{topicName(e, x.k)}</span><span className="num" style={{ fontWeight: 650 }}>{x.a}/{x.b}</span>
          <span className="bar" title={`${Math.round(x.p * 100)}%`}><i style={{ width: `${x.p * 100}%` }} /></span>
          {x.p < 0.75 ? <L className="small" href={`/course/${e.id}/${x.k}`}>{t('results.practise')}<span className="vh">: {topicName(e, x.k)}</span></L> : <span />}</div></li>)}</ul></section>
      <section className="sect" aria-labelledby="rv"><div className="between"><h2 id="rv">{t('results.review')}</h2>
        <div className="chips" role="radiogroup" aria-label={t('bank.status')}>{([[true, t('bank.wrong')], [false, t('all')]] as const).map(([v, name]) => <button key={name} type="button" role="radio" aria-checked={wrongOnly === v} className="chip" onClick={() => setWrongOnly(v)}>{name}</button>)}</div></div>
        {!data ? <LoadState error={error} retry={retry} /> : <ol className="list" style={{ display: 'grid' }}>{list.map(({ q, i, a }) => {
          const ok = isRight(q, a)
          const p = q.p ? data.passages[q.p] : undefined
          return <li key={q.id}><details style={{ paddingBlock: '0.8rem' }}><summary style={{ cursor: 'pointer' }}><b className="num">{i + 1}.</b> <span style={{ color: ok ? 'var(--good)' : 'var(--bad)', fontWeight: 650 }}>{ok ? t('q.right') : t('q.wrong')}</span>, <span lang={e.lang}>{topicName(e, q.t)}</span></summary>
            <div className="stack" style={{ marginTop: '1rem' }}>{p && <details><summary>{t('q.passage')}{p.title && `: ${p.title}`}</summary><PassageView p={p} lang={e.lang} /></details>}
              <div lang={e.lang}><Rich text={q.s} /></div>
              {'c' in q && q.k !== 'match' && <ol lang={e.lang} style={{ listStyle: 'upper-alpha', paddingInlineStart: '1.6rem', display: 'grid', gap: '0.3rem' }}>{q.c.map((c, j) => <li key={j}>{inline(c)}</li>)}</ol>}
              <p>{t('results.your')}: <span lang={e.lang}>{inline(answerText(q, a) || t('results.noAnswer'))}</span><br /><b>{inline(t('q.answer', { a: keyText(q) }))}</b></p>
              <div className="aside" lang={q.er && (lang === 'ru' || lang === 'kk') ? 'ru' : e.lang === 'ko' ? 'en' : e.lang}><Rich text={q.er && (lang === 'ru' || lang === 'kk') ? q.er : q.e} /></div></div></details></li>
        })}</ol>}
      </section>
    </>
  )
}
