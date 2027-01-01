'use client'
import { create } from 'zustand'
import { persist } from 'zustand/middleware'

/** How the site looks on this device. Progress lives in store.ts and follows the account; this does not. */
export type Ui = {
  theme: 'auto' | 'light' | 'dark'
  /** Brightness of the page in percent. */
  bright: number
  /** Text size in percent. */
  size: number
  /** `auto` means snow from December to February. */
  snow: 'auto' | 'on' | 'off'
  calm: boolean
  /** Language of the questions for the exam that is taken in Kazakh or Russian. */
  ent: 'auto' | 'ru' | 'kk'
  /** Whether results may be sent to the AI. */
  ai: boolean
  /** The person said that they are 18 or older. Some AI services may only answer adults. */
  adult: boolean
}
export const UI: Ui = { theme: 'auto', bright: 100, size: 100, snow: 'auto', calm: false, ent: 'auto', ai: true, adult: false }
type Store = Ui & { ready: boolean; put: (x: Partial<Ui>) => void }

export const useUi = create<Store>()(
  persist((set) => ({ ...UI, ready: false, put: (x) => set(x) }), {
    name: 'freeprep-ui',
    version: 1,
    skipHydration: true,
    partialize: ({ theme, bright, size, snow, calm, ent, ai, adult }) => ({ theme, bright, size, snow, calm, ent, ai, adult }),
  }),
)

export function applyUi(u: Ui) {
  const h = document.documentElement
  if (u.theme === 'auto') delete h.dataset.theme
  else h.dataset.theme = u.theme
  h.style.fontSize = u.size === 100 ? '' : `${u.size}%`
  if (u.calm) h.dataset.calm = ''
  else delete h.dataset.calm
  if (u.bright < 100) h.style.setProperty('--dim', String((100 - u.bright) / 100))
  else h.style.removeProperty('--dim')
}
export const winter = (d = new Date()) => d.getMonth() === 11 || d.getMonth() < 2
