import type { ReactNode } from 'react'

const P: Record<string, ReactNode> = {
  learn: <><path d="M4 5.5h6a2 2 0 0 1 2 2V20a2.5 2.5 0 0 0-2.5-2H4z" /><path d="M20 5.5h-6a2 2 0 0 0-2 2V20a2.5 2.5 0 0 1 2.5-2H20z" /></>,
  courses: <><rect x="4" y="4" width="7" height="7" rx="1" /><rect x="13" y="4" width="7" height="7" rx="1" /><rect x="4" y="13" width="7" height="7" rx="1" /><path d="M16.5 13.5v6M13.5 16.5h6" /></>,
  bank: <><path d="M4 7.5h16v12H4z" /><path d="M7 4.5h10M9 12h6M9 15.5h4" /></>,
  mock: <><circle cx="12" cy="13" r="7" /><path d="M12 9v4l2.5 2M9.5 3h5M12 3v3" /></>,
  results: <path d="M4 20V4M4 20h16M8 16v-4M12.5 16V8M17 16v-6" />,
  advisor: <><path d="M4 5h16v11H11l-4.5 3.5V16H4z" /><path d="M8 9h8M8 12h5" /></>,
  career: <><circle cx="12" cy="12" r="8" /><path d="m15.5 8.5-2.2 4.8-4.8 2.2 2.2-4.8z" /></>,
  library: <path d="M5 4v16M9 4v16M13 4.5l5 15M5 8h4M5 16h4" />,
  account: <><circle cx="12" cy="8.5" r="3.5" /><path d="M5 20c.8-3.6 3.5-5.5 7-5.5s6.2 1.9 7 5.5" /></>,
  more: <path d="M4 7h16M4 12h16M4 17h16" />,
  globe: <><circle cx="12" cy="12" r="8" /><path d="M4 12h16M12 4c2.4 2.2 3.5 5 3.5 8s-1.1 5.8-3.5 8c-2.4-2.2-3.5-5-3.5-8S9.6 6.2 12 4z" /></>,
  close: <path d="m6 6 12 12M18 6 6 18" />,
  check: <path d="m5 12.5 4.5 4.5L19 7.5" />,
  play: <path d="M8 5.5v13l10.5-6.5z" fill="currentColor" />,
  stop: <rect x="7" y="7" width="10" height="10" rx="1" fill="currentColor" />,
  flag: <path d="M6 21V4M6 5h11l-2.5 4L17 13H6" />,
  settings: <path d="M4 7h9M17 7h3M4 17h3M11 17h9M15 4.5v5M9 14.5v5M4 12h16" />,
  theme: <><circle cx="12" cy="12" r="4" /><path d="M12 3v2.5M12 18.5V21M3 12h2.5M18.5 12H21M5.6 5.6l1.8 1.8M16.6 16.6l1.8 1.8M5.6 18.4l1.8-1.8M16.6 7.4l1.8-1.8" /></>,
  lock: <><rect x="5" y="10.5" width="14" height="9.5" rx="2" /><path d="M8 10.5V8a4 4 0 0 1 8 0v2.5" /></>,
  spark: <path d="M12 3.5c.8 4.6 3 7 8 8.5-5 1.5-7.2 3.9-8 8.5-.8-4.6-3-7-8-8.5 5-1.5 7.2-3.9 8-8.5z" fill="currentColor" />,
  mine: <><rect x="4" y="5" width="16" height="14" rx="2" /><path d="m4.5 7 7.5 6 7.5-6" /></>,
  snow: <path d="M12 3v18M4.2 7.5l15.6 9M19.8 7.5l-15.6 9M9.5 4.5 12 7l2.5-2.5M9.5 19.5 12 17l2.5 2.5" />,
  mail: <><rect x="4" y="5" width="16" height="14" rx="2" /><path d="m4.5 7 7.5 6 7.5-6" /></>,
  out: <path d="M14 4h6v6M20 4l-9 9M18 14v6H4V6h6" />,
  search: <><circle cx="11" cy="11" r="6" /><path d="m15.5 15.5 4.5 4.5" /></>,
  send: <path d="M3.5 11.5 20.5 4l-5 16-4-6.5zM11.5 13.5l9-9.5" />,
}
export function Icon({ name, className }: { name: keyof typeof P | string; className?: string }) {
  return <svg className={className} viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth="1.7" strokeLinecap="round" strokeLinejoin="round" aria-hidden="true" width="1.35em" height="1.35em">{P[name]}</svg>
}
export function Plane({ className }: { className?: string }) {
  return (
    <svg className={className} viewBox="0 0 48 48" aria-hidden="true">
      <path d="M44 5 4 21.5l12.5 5z" fill="var(--sky)" /><path d="M44 5 16.5 26.5 20 41z" fill="var(--mail-blue)" /><path d="m44 5-24 36 7-10.5 9 5.5z" fill="var(--orange)" />
    </svg>
  )
}

/** Drawings on the stamps, one for each kind of subject. White on the stamp colour. */
const G: Record<string, ReactNode> = {
  parabola: <><path d="M10 6v28M4 30h32" opacity=".55" /><path d="M9 8c3 22 17 22 20 0" /></>,
  quote: <path d="M8 24c0-8 3-12 8-14M8 24a4.5 4.5 0 1 0 9 0 4.5 4.5 0 0 0-9 0M23 24c0-8 3-12 8-14M23 24a4.5 4.5 0 1 0 9 0 4.5 4.5 0 0 0-9 0" />,
  shanyrak: <><circle cx="20" cy="20" r="12.5" /><path d="M32.5 20.0L36.5 20.0M31.5 24.8L35.2 26.3M28.8 28.8L31.7 31.7M24.8 31.5L26.3 35.2M20.0 32.5L20.0 36.5M15.2 31.5L13.7 35.2M11.2 28.8L8.3 31.7M8.5 24.8L4.8 26.3M7.5 20.0L3.5 20.0M8.5 15.2L4.8 13.7M11.2 11.2L8.3 8.3M15.2 8.5L13.7 4.8M20.0 7.5L20.0 3.5M24.8 8.5L26.3 4.8M28.8 11.2L31.7 8.3M31.5 15.2L35.2 13.7" /><path d="M11.5 11c5 2.5 15 12.5 17.5 17.5M14.5 8.8c5 3 14 12 16.5 16.5M9 14.5c4.5 2.5 13.5 11.5 16.5 16.5M28.5 11C23.5 13.5 13.5 23.5 11 28.5M25.5 8.8c-5 3-14 12-16.5 16.5M31 14.5c-4.5 2.5-13.5 11.5-16.5 16.5" /></>,
  pencil: <><path d="m8 32 2-8L28 6l6 6-18 18z" /><path d="m24.5 9.5 6 6M10 24l6 6" /></>,
  globe: <><circle cx="20" cy="20" r="14" /><path d="M6 20h28M20 6c5 4 7 9 7 14s-2 10-7 14c-5-4-7-9-7-14s2-10 7-14M8.5 12h23M8.5 28h23" /></>,
  hangul: <text x="20" y="29" textAnchor="middle" fontSize="25" fontWeight="700" fill="currentColor" stroke="none">한</text>,
  hanzi: <text x="20" y="29" textAnchor="middle" fontSize="25" fontWeight="700" fill="currentColor" stroke="none">文</text>,
  kana: <text x="20" y="29" textAnchor="middle" fontSize="25" fontWeight="700" fill="currentColor" stroke="none">あ</text>,
  bars: <path d="M7 34V20h6v14M17 34V8h6v26M27 34V15h6v19M4 34h32" />,
  integral: <path d="M26 7c-5-2-6 2-6.5 6L18 27c-.5 4-1.5 8-6.5 6M27 17l7 8M34 17l-7 8" />,
  bell: <path d="M4 32c9 0 10-22 16-22s7 22 16 22M20 10v22" />,
  code: <path d="m13 11-9 9 9 9M27 11l9 9-9 9M23 8l-6 24" />,
  leaf: <path d="M8 32C6 16 16 7 33 7c1 17-8 26-22 23M8 34c4-9 9-14 17-19" />,
  hexagon: <><path d="m20 5 13 7.5v15L20 35 7 27.5v-15z" /><path d="m20 11 8 4.5v9" /></>,
  atom: <><circle cx="20" cy="20" r="2.5" fill="currentColor" /><ellipse cx="20" cy="20" rx="15" ry="6" /><ellipse cx="20" cy="20" rx="15" ry="6" transform="rotate(60 20 20)" /><ellipse cx="20" cy="20" rx="15" ry="6" transform="rotate(120 20 20)" /></>,
  mind: <path d="M14 34v-5h-4v-6l-3-1 3-5c0-7 5-11 11-11s11 4 11 11c0 5-3 7-4 10v7M16 17c0-4 9-4 9 0s-5 3-5 7" />,
  column: <path d="M6 13 20 5l14 8zM10 16v14M17 16v14M23 16v14M30 16v14M6 34h28" />,
  curve: <><path d="M7 6v28h28" /><path d="M10 9c4 12 10 18 22 20M10 29C18 27 26 20 32 9" /></>,
  note: <><path d="M15 29V8l16-3v21" /><ellipse cx="11" cy="29.5" rx="4.2" ry="3.2" fill="currentColor" /><ellipse cx="27" cy="26.5" rx="4.2" ry="3.2" fill="currentColor" /></>,
  brush: <path d="M33 6 17 22M17 22c-4 0-5 2-6 5s-3 5-6 6c6 3 16 1 16-7 0-2-2-4-4-4" />,
  scales: <path d="M20 6v28M12 34h16M8 12h24M8 12l-4 11h8zM32 12l-4 11h8z" />,
}
export function Glyph({ name }: { name: string }) {
  return <svg viewBox="0 0 40 40" fill="none" stroke="currentColor" strokeWidth="2" strokeLinecap="round" strokeLinejoin="round" aria-hidden="true">{G[name] ?? G.globe}</svg>
}
