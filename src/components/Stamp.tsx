'use client'
import { stampColor } from '@/lib/colors'
import { Glyph } from './Icons'

/** A course as a postage stamp. The value in the corner is mastery in percent, like the price on a real stamp. */
export function Stamp({ exam, value, mark, width = '7.5rem' }: { exam: { track: string; glyph: string; short: string; lang: string }; value?: number; mark?: string; width?: string }) {
  return (
    <span className="stamp" style={{ width, ['--c' as string]: stampColor(exam) }}>
      <span className="stamp-paper">
        <span className="art">
          <Glyph name={exam.glyph} />
          {value !== undefined && <span className="val">{value}</span>}
        </span>
        <span className="name" lang={exam.lang}>{exam.short}</span>
      </span>
      {mark && <Postmark text={mark} />}
    </span>
  )
}

export function Postmark({ text, sub }: { text: string; sub?: string }) {
  return (
    <svg className="mark" viewBox="0 0 120 60" fill="none" stroke="currentColor" strokeWidth="2" aria-hidden="true">
      <circle cx="30" cy="30" r="27" /><circle cx="30" cy="30" r="19" strokeWidth="1" />
      <text x="30" y={sub ? 33 : 37} textAnchor="middle" fontSize="20" fontWeight="700" fill="currentColor" stroke="none">{text}</text>
      {sub && <text x="30" y="42" textAnchor="middle" fontSize="8" fill="currentColor" stroke="none">{sub}</text>}
      <path d="M58 14c10-5 14 5 24 0s14 5 24 0 8 2 12 0M60 26c10-5 14 5 24 0s14 5 24 0 8 2 12 0M60 38c10-5 14 5 24 0s14 5 24 0 8 2 12 0M58 50c10-5 14 5 24 0s14 5 24 0 8 2 12 0" />
    </svg>
  )
}
