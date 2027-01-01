'use client'
import { useMemo, useState } from 'react'
import { L, useT } from '@/components/I18n'
import { Icon } from '@/components/Icons'
import { LevelMark } from '@/components/Level'
import { Practice } from '@/components/Practice'
import { Rich } from '@/components/Rich'
import { LoadState } from '@/components/Shell'
import { Links } from '@/components/Links'
import { dirIdOf, topicsOf } from '@/lib/catalog'
import { useExams } from '@/lib/exams'
import { linksFor, videosFor, videoSearch, type VideoMap } from '@/lib/library'
import { levelOf } from '@/lib/progress'
import { useStore } from '@/lib/store'
import { pickSet, useJson, usePool, visible } from '@/lib/useCourse'

export function Topic({ id, topic }: { id: string; topic: string }) {
  const { t, lang } = useT()
  const { ex, kk } = useExams()
  const e = ex[id]
  const topics = topicsOf(e)
  const at = topics.findIndex((x) => x.id === topic)
  const me = topics[at]
  const next = topics[at + 1]
  const s = useStore()
  const data = usePool(id, topic, kk)
  const notes = useJson<Record<string, string>>(e.deep ? `/data/notes/${id}${kk && e.kk ? '.kk' : ''}.json` : null)
  const taken = s.mocks.some((m) => m.course === id && m.topics)
  const [round, setRound] = useState(0)
  const [size, setSize] = useState(10)
  const pool = useMemo(() => (data.data ? visible(data.data.items, taken) : []), [data.data, topic, taken])
  // `seen` is read once per set on purpose: the set must not change while the student is answering.
  const set = useMemo(() => pickSet(pool, size, useStore.getState().seen), [pool, round, size])
  const note = notes.data?.[topic]?.split('\n|||\n')
  const done = Boolean(s.read[`${id}/${topic}`])
  return (
    <>
      <nav className="small" style={{ marginBottom: '0.75rem' }}><L href={`/my/${dirIdOf(id)}`}>{t('learn.mine')}</L> / <L href={`/course/${id}`} lang={e.lang}>{e.title}</L></nav>
      <header className="head"><h1 lang={e.lang}>{me.name}</h1><div className="between"><p lang={e.lang}>{me.unitName}</p>{e.deep && <LevelMark level={levelOf(s.stats[id]?.[topic])} />}</div></header>
      <Video key={topic} id={id} topic={topic} />
      <section className="sect" aria-labelledby="notes">
        <h2 id="notes">{t('topic.notes')}</h2>
        {!e.deep ? <p className="muted">{t('topic.noNotes')}</p> : !notes.data ? <LoadState error={notes.error} retry={notes.retry} /> : note ? <div lang={note[1] && (lang === 'ru' || lang === 'kk') ? 'ru' : e.lang === 'ko' ? 'en' : e.lang}><Rich text={note[1] && (lang === 'ru' || lang === 'kk') ? note[1] : note[0]} labels={{ example: t('topic.example'), careful: t('topic.careful') }} /></div> : <p className="muted">{t('topic.noNotes')}</p>}
      </section>
      <section className="sect" aria-labelledby="practice">
        <div className="between"><div><h2 id="practice">{t('topic.practice')}</h2>{pool.length > 0 && <p className="muted small" style={{ marginTop: '0.3rem' }}>{t('topic.left', { n: pool.filter((q) => s.seen[q.id] === undefined).length, all: pool.length })}</p>}</div>
          {pool.length > 10 && <div className="chips" role="radiogroup" aria-label={t('bank.count')}>{[5, 10, 20, 40].map((x) => <button key={x} type="button" role="radio" aria-checked={x === size} className="chip" onClick={() => setSize(x)}>{x}</button>)}</div>}</div>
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
  const { t, lang, list, langName } = useT()
  const { ex } = useExams()
  const e = ex[id]
  const data = useJson<VideoMap>(`/data/videos/${id}.json`)
  const videos = useMemo(() => (data.data ? videosFor(data.data, e, topic, lang) : []), [data.data, e, topic, lang])
  const [at, setAt] = useState(0)
  const [on, setOn] = useState(false)
  const v = videos[at]
  const more = <a href={videoSearch(e, topic)} target="_blank" rel="noopener noreferrer">{t('topic.moreVideos')}</a>
  if (!data.data && !data.error) return <div className="video"><div className="screen" /></div>
  return (
    <section aria-label={t('topic.video')} className="video">
      {v ? <>
        <div className="screen">
          {on ? <iframe title={v.title} src={`https://www.youtube-nocookie.com/embed/${v.list ? `videoseries?list=${v.list}&` : `${v.id}?`}autoplay=1&rel=0`} allow="autoplay; encrypted-media; picture-in-picture; fullscreen" allowFullScreen />
            : <button type="button" onClick={() => setOn(true)}>
              <Cover key={v.id} id={v.id} />
              <span className="play"><Icon name="play" /></span>
              <span className="cap"><bdi lang={v.lang}>{v.title}</bdi></span>
            </button>}
        </div>
        {videos.length > 1 && <ul className="playlist">{videos.map((x, i) => (
          <li key={x.list ?? x.id}><button type="button" aria-pressed={i === at} onClick={() => { setAt(i); setOn(true) }}>
            <Icon name="play" />
            <span><span><bdi lang={x.lang}>{x.title}</bdi></span><span className="small muted">{list(x.list && t('topic.playlist'), x.by, x.lang !== lang && langName(x.lang))}</span></span>
          </button></li>
        ))}</ul>}
        <p className="small muted between"><span>{videos.length === 1 && v.by ? t('topic.videoBy', { name: v.by }) : ''}</span>{more}</p>
      </> : <p className="muted">{t('topic.noVideo')} {more}</p>}
    </section>
  )
}

function Cover({ id }: { id: string }) {
  const [ok, setOk] = useState(Boolean(id))
  return ok ? <img src={`https://i.ytimg.com/vi/${id}/hqdefault.jpg`} alt="" loading="lazy" onError={() => setOk(false)} /> : null
}
