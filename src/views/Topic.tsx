'use client'
import { useEffect, useMemo, useState } from 'react'
import { L, useT } from '@/components/I18n'
import { Icon } from '@/components/Icons'
import { LevelMark } from '@/components/Level'
import { Practice } from '@/components/Practice'
import { Rich } from '@/components/Rich'
import { LoadState } from '@/components/Shell'
import { Links } from '@/components/Links'
import { byId, topicsOf } from '@/lib/catalog'
import { linksFor, videoFor, videoSearch } from '@/lib/library'
import { levelOf } from '@/lib/progress'
import { useStore } from '@/lib/store'
import { pickSet, useCourse, useJson, visible } from '@/lib/useCourse'

export function Topic({ id, topic }: { id: string; topic: string }) {
  const { t, lang } = useT()
  const e = byId[id]
  const topics = topicsOf(e)
  const at = topics.findIndex((x) => x.id === topic)
  const me = topics[at]
  const next = topics[at + 1]
  const s = useStore()
  const data = useCourse(e.deep ? id : null)
  const notes = useJson<Record<string, string>>(e.deep ? `/data/notes/${id}.json` : null)
  const taken = s.mocks.some((m) => m.course === id && m.topics)
  const [round, setRound] = useState(0)
  const pool = useMemo(() => (data.data ? visible(data.data.items, taken).filter((q) => q.t === topic) : []), [data.data, topic, taken])
  // `seen` is read once per set on purpose: the set must not change while the student is answering.
  const set = useMemo(() => pickSet(pool, 5, useStore.getState().seen), [pool, round])
  const note = notes.data?.[topic]?.split('\n|||\n')
  const done = Boolean(s.read[`${id}/${topic}`])
  return (
    <>
      <nav className="small" style={{ marginBottom: '0.75rem' }}><L href={`/course/${id}`} lang={e.lang}>{e.title}</L></nav>
      <header className="head"><h1 lang={e.lang}>{me.name}</h1><div className="between"><p lang={e.lang}>{me.unitName}</p>{e.deep && <LevelMark level={levelOf(s.stats[id]?.[topic])} />}</div></header>
      <Video key={topic} id={id} topic={topic} />
      <section className="sect" aria-labelledby="notes">
        <h2 id="notes">{t('topic.notes')}</h2>
        {!e.deep ? <p className="muted">{t('topic.noNotes')}</p> : !notes.data ? <LoadState error={notes.error} retry={notes.retry} /> : note ? <div lang={note[1] && (lang === 'ru' || lang === 'kk') ? 'ru' : e.lang === 'ko' ? 'en' : e.lang}><Rich text={note[1] && (lang === 'ru' || lang === 'kk') ? note[1] : note[0]} labels={{ example: t('topic.example'), careful: t('topic.careful') }} /></div> : <p className="muted">{t('topic.noNotes')}</p>}
      </section>
      <section className="sect" aria-labelledby="practice">
        <h2 id="practice">{t('topic.practice')}</h2>
        {!e.deep ? <><p className="muted">{t('topic.noPractice')}</p><Links items={linksFor(e, lang).slice(0, 4)} />
          <div className="row"><button type="button" className={`btn ${done ? 'line' : ''}`} disabled={done} onClick={() => s.markRead(id, topic)}>{done && <Icon name="check" />}{done ? t('topic.done') : t('topic.markDone')}</button></div></>
          : !data.data ? <LoadState error={data.error} retry={data.retry} /> : <Practice course={id} lang={e.lang} data={data.data} set={set} onAgain={() => setRound(round + 1)} />}
      </section>
      <div className="between sect" style={{ display: 'flex' }}>
        {next ? <L className="btn line" href={`/course/${id}/${next.id}`}>{t('topic.nextTopic')}: <span lang={e.lang}>{next.name}</span></L> : <L className="btn line" href={`/course/${id}`}>{e.title}</L>}
        <L className="btn quiet" href={`/advisor?about=${id}/${topic}`}>{t('topic.askAdvisor')}</L>
      </div>
    </>
  )
}

/** The player loads only after a click, so a topic page stays light and YouTube sets no cookies before that. */
function Video({ id, topic }: { id: string; topic: string }) {
  const { t } = useT()
  const v = videoFor(id, topic)
  const [on, setOn] = useState(false)
  const [img, setImg] = useState(true)
  useEffect(() => setOn(false), [id, topic])
  const more = <a href={videoSearch(byId[id], topic)} target="_blank" rel="noopener noreferrer">{t('topic.moreVideos')}</a>
  return (
    <section aria-label={t('topic.video')} className="stack" style={{ gap: '0.6rem', maxWidth: '46rem', marginInline: 'auto' }}>
      {v ? <>
        <div style={{ position: 'relative', aspectRatio: '16 / 9', borderRadius: 10, overflow: 'hidden', background: '#10243a' }}>
          {on ? <iframe title={v.title} src={`https://www.youtube-nocookie.com/embed/${v.id}?autoplay=1&rel=0`} allow="autoplay; encrypted-media; picture-in-picture; fullscreen" allowFullScreen style={{ position: 'absolute', inset: 0, width: '100%', height: '100%', border: 0 }} />
            : <button type="button" onClick={() => setOn(true)} style={{ position: 'absolute', inset: 0, width: '100%', border: 0, padding: 0, background: 'none', color: '#fff' }}>
              {img && <img src={`https://i.ytimg.com/vi/${v.id}/hqdefault.jpg`} alt="" loading="lazy" onError={() => setImg(false)} style={{ position: 'absolute', inset: 0, width: '100%', height: '100%', objectFit: 'cover' }} />}
              <span style={{ position: 'absolute', inset: 'auto 0 0', display: 'flex', gap: '0.8rem', alignItems: 'center', padding: '0.9rem 1rem', background: 'rgb(16 36 58 / 0.82)', textAlign: 'start', fontWeight: 650 }}><Icon name="play" /><span lang={v.lang}>{v.title}</span></span>
            </button>}
        </div>
        <p className="small muted between"><span>{t('topic.videoBy', { name: v.by })}</span>{more}</p>
      </> : <p className="muted">{t('topic.noVideo')} {more}</p>}
    </section>
  )
}
