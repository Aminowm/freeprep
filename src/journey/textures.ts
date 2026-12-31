import * as THREE from 'three'

const font = (kind: '--display' | '--body') => getComputedStyle(document.documentElement).getPropertyValue(kind)
function canvas(w: number, h: number) {
  const c = document.createElement('canvas')
  c.width = w; c.height = h
  return { c, g: c.getContext('2d')! }
}
function texture(c: HTMLCanvasElement) {
  const t = new THREE.CanvasTexture(c)
  t.colorSpace = THREE.SRGBColorSpace
  t.anisotropy = 8
  return t
}
export const fontsReady = () => Promise.allSettled([document.fonts.load('700 60px "Sofia Sans Extra Condensed Variable"', 'Aя'), document.fonts.load('500 40px "Sofia Sans Variable"', 'Aя')])

function fit(g: CanvasRenderingContext2D, text: string, max: number, size: number, weight: number, family: string) {
  do g.font = `${weight} ${size}px ${family}`
  while (g.measureText(text).width > max && (size -= 4) > 24)
}

/** The written side: airmail edge and the words the student is choosing. */
export function letterTexture() {
  const { c, g } = canvas(1024, 1449)
  const t = texture(c)
  const draw = (o: { dear: string; ask: string; dest: string; place: string; year: string; rtl: boolean }) => {
    const W = c.width, HH = c.height, b = 34
    g.fillStyle = '#fbfdff'; g.fillRect(0, 0, W, HH)
    g.save(); g.beginPath(); g.rect(0, 0, W, HH); g.rect(b, b, W - 2 * b, HH - 2 * b); g.clip('evenodd')
    for (let i = -HH, k = 0; i < W + HH; i += 62, k++) {
      g.fillStyle = k % 2 ? '#2b63ad' : '#d9483b'
      g.beginPath(); g.moveTo(i, HH); g.lineTo(i + 38, HH); g.lineTo(i + 38 + HH, 0); g.lineTo(i + HH, 0); g.fill()
    }
    g.restore()
    const x = o.rtl ? W - 120 : 120
    g.textAlign = o.rtl ? 'right' : 'left'; g.direction = o.rtl ? 'rtl' : 'ltr'; g.textBaseline = 'alphabetic'
    g.fillStyle = '#10243a'
    fit(g, o.dear, W - 240, 62, 500, font('--body')); g.fillText(o.dear, x, 420)
    fit(g, o.ask, W - 240, 62, 500, font('--body')); g.fillText(o.ask, x, 540)
    g.strokeStyle = '#8fa5b9'; g.lineWidth = 3
    if (o.dest) { fit(g, o.dest, W - 240, 170, 800, font('--display')); g.fillStyle = '#1f55a0'; g.fillText(o.dest, x, 720) }
    g.beginPath(); g.moveTo(120, 752); g.lineTo(W - 120, 752); g.stroke()
    const second = [o.place, o.year].filter(Boolean).join(', ')
    if (second) { g.fillStyle = '#10243a'; fit(g, second, W - 240, 84, 700, font('--display')); g.fillText(second, x, 860) }
    g.beginPath(); g.moveTo(120, 890); g.lineTo(W - 120, 890); g.stroke()
    g.strokeStyle = '#c9d6e2'
    for (const y of [1020, 1110, 1200]) { g.beginPath(); g.moveTo(120, y); g.lineTo(y === 1200 ? W - 460 : W - 120, y); g.stroke() }
    t.needsUpdate = true
  }
  return { t, draw }
}

/** The other side: the fine blue pattern printed inside airmail envelopes. */
export function patternTexture() {
  const { c, g } = canvas(512, 724)
  g.fillStyle = '#e6f0fa'; g.fillRect(0, 0, 512, 724)
  g.strokeStyle = '#a9c8e8'; g.lineWidth = 3
  for (let y = -40; y < 760; y += 16) {
    g.beginPath()
    for (let x = 0; x <= 512; x += 8) g.lineTo(x, y + Math.sin(x / 20 + y / 60) * 7)
    g.stroke()
  }
  return texture(c)
}

/** A paper ring printed like a postmark, with the exam name around it. */
export function gateTexture(name: string) {
  const { c, g } = canvas(1024, 1024)
  const R = 500
  g.translate(512, 512)
  g.fillStyle = '#fbfdff'
  g.beginPath(); g.arc(0, 0, R, 0, 7); g.arc(0, 0, 330, 0, 7, true); g.fill()
  g.strokeStyle = '#1f55a0'; g.lineWidth = 9
  for (const r of [478, 352]) { g.beginPath(); g.arc(0, 0, r, 0, 7); g.stroke() }
  g.fillStyle = '#1f55a0'; g.textAlign = 'center'; g.textBaseline = 'middle'
  g.font = `800 112px ${font('--display')}`
  const chars = [...name]
  const wide = chars.map((ch) => g.measureText(ch).width + 8)
  const arc = wide.reduce((a, b) => a + b, 0) / 415
  const times = Math.max(1, Math.min(4, Math.floor((Math.PI * 2) / (arc + 0.45))))
  for (let k = 0; k < times; k++) {
    let a = (k * Math.PI * 2) / times - arc / 2
    chars.forEach((ch, i) => { a += wide[i] / 830; g.save(); g.rotate(a); g.fillText(ch, 0, -415); g.restore(); a += wide[i] / 830 })
    g.save(); g.rotate(((k + 0.5) * Math.PI * 2) / times); g.beginPath(); g.arc(0, -415, 14, 0, 7); g.fillStyle = '#d9483b'; g.fill(); g.restore(); g.fillStyle = '#1f55a0'
  }
  return texture(c)
}

export function stampTexture(color: string, name: string, svg: SVGElement | null) {
  const { c, g } = canvas(300, 360)
  const t = texture(c)
  const draw = (img?: HTMLImageElement) => {
    g.globalCompositeOperation = 'source-over'
    g.clearRect(0, 0, 300, 360)
    g.fillStyle = '#fffdf8'; g.fillRect(0, 0, 300, 360)
    g.globalCompositeOperation = 'destination-out'
    for (let i = 0; i <= 10; i++) for (const y of [0, 360]) { g.beginPath(); g.arc(i * 30, y, 9, 0, 7); g.fill() }
    for (let i = 0; i <= 12; i++) for (const x of [0, 300]) { g.beginPath(); g.arc(x, i * 30, 9, 0, 7); g.fill() }
    g.globalCompositeOperation = 'source-over'
    g.fillStyle = color; g.fillRect(26, 26, 248, 236)
    if (img) g.drawImage(img, 70, 64, 160, 160)
    g.fillStyle = '#10243a'; g.textAlign = 'center'; g.textBaseline = 'middle'
    fit(g, name, 250, 54, 800, font('--display')); g.fillText(name, 150, 302)
    t.needsUpdate = true
  }
  draw()
  if (svg) {
    const copy = svg.cloneNode(true) as SVGElement
    copy.setAttribute('width', '160'); copy.setAttribute('height', '160'); copy.setAttribute('xmlns', 'http://www.w3.org/2000/svg')
    copy.style.color = '#fff'
    const img = new Image()
    img.onload = () => draw(img)
    img.src = `data:image/svg+xml;charset=utf-8,${encodeURIComponent(new XMLSerializer().serializeToString(copy).replaceAll('currentColor', '#ffffff'))}`
  }
  return t
}

export function signTexture() {
  const { c, g } = canvas(1024, 128)
  const t = texture(c)
  return { t, draw: (name: string) => {
    g.fillStyle = '#fbf3ea'; g.fillRect(0, 0, 1024, 128)
    g.fillStyle = '#10243a'; g.textAlign = 'center'; g.textBaseline = 'middle'
    fit(g, name, 940, 92, 800, font('--display')); g.fillText(name, 512, 68)
    t.needsUpdate = true
  } }
}
