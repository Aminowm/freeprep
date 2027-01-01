'use client'
import { usePathname } from 'next/navigation'
import { useEffect, useRef, useState } from 'react'
import { useUi, winter } from '@/lib/ui'

/** Slow snow behind the pages and a string of lights above them. Off in a mock, with reduced motion and in the warm months. */
export function Snow() {
  const snow = useUi((s) => s.snow), calm = useUi((s) => s.calm), ready = useUi((s) => s.ready)
  const [still, setStill] = useState(true)
  const canvas = useRef<HTMLCanvasElement>(null)
  const home = usePathname().split('/').length <= 2
  const on = ready && (snow === 'on' || (snow === 'auto' && winter()))
  useEffect(() => { const q = matchMedia('(prefers-reduced-motion: reduce)'), f = () => setStill(q.matches); f(); q.addEventListener('change', f); return () => q.removeEventListener('change', f) }, [])
  useEffect(() => { const h = document.documentElement; if (on) h.dataset.winter = ''; else delete h.dataset.winter }, [on])
  const move = on && !calm && !still
  useEffect(() => {
    const c = canvas.current, g = c?.getContext('2d')
    if (!move || !c || !g) return
    let w = 0, h = 0, id = 0, then = 0
    const size = () => { const d = Math.min(2, devicePixelRatio); w = innerWidth; h = innerHeight; c.width = w * d; c.height = h * d; g.setTransform(d, 0, 0, d, 0, 0) }
    size()
    const flakes = Array.from({ length: Math.round(Math.min(110, (w * h) / 13000)) }, () => ({ x: Math.random() * w, y: Math.random() * h, r: 1 + Math.random() ** 2 * 3.2, v: 14 + Math.random() * 26, p: Math.random() * 6.3, s: 0.4 + Math.random() * 0.7 }))
    const draw = (now: number) => {
      id = requestAnimationFrame(draw)
      if (now - then < 30) return
      const dt = Math.min(0.1, (now - then) / 1000); then = now
      g.clearRect(0, 0, w, h)
      if (document.documentElement.hasAttribute('data-exam')) return
      g.fillStyle = getComputedStyle(c).color
      for (const f of flakes) {
        f.y += f.v * dt; f.p += f.s * dt
        if (f.y > h + 6) { f.y = -6; f.x = Math.random() * w }
        g.globalAlpha = 0.35 + (f.r / 4.2) * 0.55
        g.beginPath(); g.arc(f.x + Math.sin(f.p) * 14, f.y, f.r, 0, 6.3); g.fill()
      }
    }
    id = requestAnimationFrame(draw)
    addEventListener('resize', size)
    return () => { cancelAnimationFrame(id); removeEventListener('resize', size); g.clearRect(0, 0, w, h) }
  }, [move])
  if (!on) return null
  return <>{move && <canvas ref={canvas} className={`snow ${home ? 'home' : ''}`} aria-hidden="true" />}<Lights /></>
}

const BULBS = ['#ff6b3d', '#ffc53d', '#3fb98a', '#4a9be8', '#e8588a']
function Lights() {
  return (
    <svg className="lights" aria-hidden="true" width="100%" height="34">
      <defs><pattern id="lights" width="260" height="34" patternUnits="userSpaceOnUse">
        <path d="M0 3Q65 27 130 3T260 3" fill="none" stroke="currentColor" strokeWidth="1.5" />
        {[26, 65, 104, 156, 195, 234].map((x, i) => { const u = (x % 130) / 130, y = 3 + 48 * u * (1 - u); return <g key={x} className={`bulb b${i % 3}`}><rect x={x - 2} y={y - 1} width="4" height="4" rx="1" fill="currentColor" /><path d={`M${x} ${y + 2.5}c5 4 4 9 0 11c-4-2-5-7 0-11z`} fill={BULBS[i % 5]} /></g> })}
      </pattern></defs>
      <rect width="100%" height="34" fill="url(#lights)" />
    </svg>
  )
}
