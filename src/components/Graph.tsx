import type { Graph } from '@/lib/types'

const W = 360, H = 260, L = 34, R = 14, T = 16, B = 28

/** Round steps, so that there are four to ten marks on an axis. */
function marks([a, b]: [number, number]) {
  const raw = (b - a) / 8, pow = 10 ** Math.floor(Math.log10(raw)), step = [1, 2, 5, 10].map((k) => k * pow).find((s) => s >= raw)!
  const out: number[] = []
  for (let v = Math.ceil(a / step - 1e-9) * step; v <= b + 1e-9; v += step) out.push(Math.abs(v) < 1e-9 ? 0 : Number(v.toFixed(6)))
  return out
}

/** Draws the graph of a question from its numbers. */
export function GraphView({ g, label }: { g: Graph; label: string }) {
  const X = (v: number) => L + ((v - g.x[0]) / (g.x[1] - g.x[0])) * (W - L - R)
  const Y = (v: number) => H - B - ((v - g.y[0]) / (g.y[1] - g.y[0])) * (H - T - B)
  const y0 = Y(Math.min(g.y[1], Math.max(g.y[0], 0))), x0 = X(Math.min(g.x[1], Math.max(g.x[0], 0)))
  const xs = g.b ? [] : marks(g.x).filter((v) => !g.s || Number.isInteger(v)), ys = marks(g.y).filter((v) => !g.s || Number.isInteger(v))
  const wide = g.b ? (W - L - R) / g.b.length : 0
  return (
    <figure className="graph" dir="ltr">
      <svg viewBox={`0 0 ${W} ${H}`} role="img" aria-label={label}>
        {xs.map((v) => <line key={`x${v}`} className="grid" x1={X(v)} x2={X(v)} y1={T} y2={H - B} />)}
        {ys.map((v) => <line key={`y${v}`} className="grid" x1={L} x2={W - R} y1={Y(v)} y2={Y(v)} />)}
        <line className="axis" x1={L} x2={W - R} y1={y0} y2={y0} />
        {!g.b && <line className="axis" x1={x0} x2={x0} y1={T} y2={H - B} />}
        {g.b?.map(([name, v], i) => {
          const x = L + wide * i + wide * 0.2, w = wide * 0.6, top = Y(v)
          return <g key={i}><path className="barr" d={`M${x} ${y0}V${top + 4}q0-4 4-4h${w - 8}q4 0 4 4V${y0}z`} /><text x={x + w / 2} y={top - 5} textAnchor="middle" className="strong">{v}</text><text x={x + w / 2} y={H - B + 16} textAnchor="middle">{name}</text></g>
        })}
        {xs.filter((v) => v !== 0 || g.x[0] >= 0).map((v) => <text key={`tx${v}`} x={X(v)} y={Math.min(H - 6, y0 + 15)} textAnchor="middle">{v}</text>)}
        {ys.filter((v) => v !== 0).map((v) => <text key={`ty${v}`} x={Math.max(L, x0) - 6} y={Y(v) + 4} textAnchor="end">{v}</text>)}
        {g.s?.map(([a, b, c, d], i) => <line key={i} className="seg" x1={X(a)} y1={Y(b)} x2={X(c)} y2={Y(d)} />)}
        {g.l?.map((p, i) => <polyline key={i} className="line" points={p.map(([a, b]) => `${X(a)},${Y(b)}`).join(' ')} />)}
        {g.d?.map(([a, b], i) => <circle key={i} className="dot" cx={X(a)} cy={Y(b)} r="4" />)}
        {g.o?.map(([a, b], i) => <circle key={i} className="hole" cx={X(a)} cy={Y(b)} r="4" />)}
        {g.t?.map(([a, b, name], i) => <text key={i} x={X(a)} y={Y(b)} dx={X(a) > W - 50 ? -4 : 5} dy={-6} textAnchor={X(a) > W - 50 ? 'end' : 'start'} className="tag">{name}</text>)}
        {!g.b && <><text x={W - R} y={y0 - 7} textAnchor="end" className="name">{g.xl ?? 'x'}</text><text x={x0 + 7} y={T + 3} className="name">{g.yl ?? 'y'}</text></>}
      </svg>
    </figure>
  )
}
