'use client'
import { faceOf } from '@/lib/catalog'
import { useDirs, useExams } from '@/lib/exams'
import { L, useT } from './I18n'
import { Stamp } from './Stamp'

/** Switch between the student's own directions. Nothing else is ever offered here. */
export function DirTabs({ value, set, all }: { value: string; set: (id: string) => void; all?: string }) {
  const { t } = useT()
  const dirs = useDirs()
  const { ex } = useExams()
  if (dirs.length + (all ? 1 : 0) < 2) return null
  return (
    <div className="dirtabs" role="tablist" aria-label={t('learn.mine')}>
      {all && <button type="button" role="tab" aria-selected={value === ''} onClick={() => set('')}><span>{all}</span></button>}
      {dirs.map((d) => { const f = faceOf(d, ex); return <button key={d.id} type="button" role="tab" aria-selected={value === d.id} onClick={() => set(d.id)}><Stamp exam={f} width="2rem" /><span lang={f.lang}>{f.short}</span></button> })}
    </div>
  )
}
export function Choose() {
  const { t } = useT()
  return <div className="empty"><h2>{t('learn.empty')}</h2><p className="muted">{t('learn.emptyText')}</p><div className="row"><L className="btn go" href="/courses">{t('learn.choose')}</L><L className="btn line" href="/career">{t('nav.career')}</L></div></div>
}
