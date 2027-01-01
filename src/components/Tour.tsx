'use client'
import { useState, type Ref } from 'react'
import { useT } from './I18n'
import { Icon } from './Icons'

const STEPS = [['mine', 'tour.1'], ['learn', 'tour.2'], ['bank', 'tour.3'], ['mock', 'tour.4'], ['advisor', 'tour.5'], ['settings', 'tour.6']] as const

/** Six short cards: what is where. It can be opened again from the settings. */
export function Tour({ onDone, head }: { onDone: () => void; head?: Ref<HTMLHeadingElement> }) {
  const { t } = useT()
  const [i, setI] = useState(0)
  const [icon, key] = STEPS[i]
  const last = i === STEPS.length - 1
  return (
    <div className="stack tour">
      <div className="tour-art" aria-hidden="true" key={icon}><Icon name={icon} /></div>
      <h2 ref={head} tabIndex={-1} style={{ outline: 'none' }} aria-live="polite">{t(`${key}t`)}</h2>
      <p style={{ minHeight: '5.5em' }}>{t(key)}</p>
      <div className="between"><div className="row" aria-label={t('of', { a: i + 1, b: STEPS.length })} role="img">{STEPS.map((_, k) => <i key={k} className={`pip ${k === i ? 'on' : ''}`} />)}</div>
        <div className="row">{i > 0 && <button type="button" className="btn line" onClick={() => setI(i - 1)}>{t('back')}</button>}{!last && <button type="button" className="btn quiet" onClick={onDone}>{t('tour.skip')}</button>}<button type="button" className="btn go" onClick={() => (last ? onDone() : setI(i + 1))}>{t(last ? 'tour.end' : 'next')}</button></div></div>
    </div>
  )
}
