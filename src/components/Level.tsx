'use client'
import { LEVELS, type Level } from '@/lib/progress'
import { useT } from './I18n'
export function LevelMark({ level, text = true }: { level: Level; text?: boolean }) {
  const { t } = useT()
  const name = t(`level.${LEVELS[level]}`)
  return <span className="row" style={{ gap: '0.5rem', flexWrap: 'nowrap' }}><span className="meter" aria-hidden="true">{[1, 2, 3, 4].map((i) => <i key={i} className={i <= level ? 'on' : ''} />)}</span><span className={text ? 'small muted' : 'vh'}>{name}</span></span>
}
