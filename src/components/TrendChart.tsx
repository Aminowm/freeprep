'use client'
import { useEffect, useRef, useState } from 'react'
import { useT } from './I18n'

type Point = { at: number; value: number; label: string; note: string; hollow?: boolean }

/** One exam over time. The crosshair snaps to the nearest test; the same values are in the table. */
export function TrendChart({ name, points }: { name: string; points: Point[] }) {
  const { t, date } = useT()
  const box = useRef<HTMLDivElement>(null)
  const [w, setW] = useState(640)
  const [on, setOn] = useState<number | null>(null)
  const [table, setTable] = useState(false)
  useEffect(() => {
    if (!box.current) return
    const o = new ResizeObserver(([e]) => setW(Math.max(260, e.contentRect.width)))
    o.observe(box.current)
    return () => o.disconnect()
  }, [table])
  const h = 230, l = 40, r = 18, top = 18, b = 34
  const t0 = points[0].at, t1 = points[points.length - 1].at
  // Tests taken on the same day still need room, so close dates are spread evenly.
  const even = t1 - t0 < 864e5 * 2
  const x = (i: number) => points.length === 1 ? (l + w - r) / 2 : l + (w - l - r) * (even ? i / (points.length - 1) : (points[i].at - t0) / (t1 - t0))
  const y = (v: number) => top + (h - top - b) * (1 - v / 100)
  const near = (px: number) => points.reduce((best, _, i) => (Math.abs(x(i) - px) < Math.abs(x(best) - px) ? i : best), 0)
  const p = on === null ? null : points[on]
  const f = (at: number) => date(at, { day: 'numeric', month: 'short' })
  return (
    <figure className="stack" style={{ gap: '0.5rem' }}>
      <figcaption className="between"><span className="small muted">{name}. {t('results.trendHint')}</span><button type="button" className="btn quiet small" onClick={() => setTable(!table)}>{t(table ? 'results.chart' : 'results.table')}</button></figcaption>
      {table ? <div className="scroll"><table className="table"><thead><tr><th scope="col">{t('results.date')}</th><th scope="col">{t('results.test')}</th><th scope="col">{t('results.score')}</th><th scope="col">%</th></tr></thead>
        <tbody>{points.map((q, i) => <tr key={i}><td>{date(q.at)}</td><td>{q.note}</td><td>{q.label}</td><td>{q.value}</td></tr>)}</tbody></table></div> : (
        <div ref={box} dir="ltr" style={{ position: 'relative' }}>
          <svg width={w} height={h} role="img" aria-label={`${name}. ${t('results.first', { n: points[0].value, m: points[points.length - 1].value })}`} tabIndex={0} style={{ display: 'block', touchAction: 'pan-y' }}
            onPointerMove={(e) => setOn(near(e.clientX - e.currentTarget.getBoundingClientRect().left))} onPointerLeave={() => setOn(null)} onFocus={() => setOn(points.length - 1)} onBlur={() => setOn(null)}
            onKeyDown={(e) => { const d = e.key === 'ArrowRight' ? 1 : e.key === 'ArrowLeft' ? -1 : 0; if (d) { e.preventDefault(); setOn(Math.min(points.length - 1, Math.max(0, (on ?? points.length - 1) + d))) } }}>
            {[0, 50, 100].map((v) => <g key={v}><line x1={l} x2={w - r} y1={y(v)} y2={y(v)} stroke="var(--line)" /><text x={l - 8} y={y(v) + 4} textAnchor="end" fontSize="13" fill="var(--muted)">{v}</text></g>)}
            {on !== null && <line x1={x(on)} x2={x(on)} y1={top} y2={h - b} stroke="var(--line-strong)" />}
            {points.length > 1 && <polyline points={points.map((q, i) => `${x(i)},${y(q.value)}`).join(' ')} fill="none" stroke="var(--series)" strokeWidth="2" strokeLinejoin="round" />}
            {points.map((q, i) => <circle key={i} cx={x(i)} cy={y(q.value)} r={on === i ? 7 : 5} fill={q.hollow ? 'var(--bg)' : 'var(--series)'} stroke={q.hollow ? 'var(--series)' : 'var(--bg)'} strokeWidth="2" />)}
            <text x={x(points.length - 1)} y={y(points[points.length - 1].value) - 12} textAnchor={points.length > 1 ? 'end' : 'middle'} fontSize="15" fontWeight="650" fill="var(--ink)">{points[points.length - 1].value}%</text>
            <text x={x(0)} y={h - 10} textAnchor={points.length > 1 ? 'start' : 'middle'} fontSize="13" fill="var(--muted)">{f(t0)}</text>
            {points.length > 1 && <text x={w - r} y={h - 10} textAnchor="end" fontSize="13" fill="var(--muted)">{f(t1)}</text>}
          </svg>
          {p && on !== null && <div role="status" style={{ position: 'absolute', top: 0, left: Math.min(Math.max(x(on) - 90, 0), w - 180), width: 180, pointerEvents: 'none', padding: '0.5rem 0.7rem', borderRadius: 8, background: 'var(--ink)', color: 'var(--bg)', fontSize: '0.9rem', lineHeight: 1.35, translate: y(p.value) < 95 ? `0 ${h - b - 70}px` : undefined }}><b>{p.value}%</b> ({p.label})<br />{p.note}<br />{f(p.at)}</div>}
        </div>
      )}
      {points.some((q) => q.hollow) && points.some((q) => !q.hollow) && !table && <p className="small muted row"><svg width="14" height="14" aria-hidden="true"><circle cx="7" cy="7" r="5" fill="var(--series)" /></svg>{t('results.ours')}<svg width="14" height="14" aria-hidden="true"><circle cx="7" cy="7" r="5" fill="none" stroke="var(--series)" strokeWidth="2" /></svg>{t('results.official')}</p>}
    </figure>
  )
}
