'use client'
import { useMemo } from 'react'
import { useT } from '@/components/I18n'
import { byId, byIdKk, dirsOf } from './catalog'
import { useStore } from './store'
import { useUi } from './ui'

/** Courses in the language the student takes the exam in. */
export function useExams() {
  const { lang } = useT()
  const ent = useUi((s) => s.ent)
  const kk = ent === 'kk' || (ent === 'auto' && lang === 'kk')
  return useMemo(() => ({ ex: kk ? byIdKk : byId, kk }), [kk])
}
/** The student's directions, at most five. */
export function useDirs() {
  const courses = useStore((s) => s.courses)
  return useMemo(() => dirsOf(courses), [courses])
}
