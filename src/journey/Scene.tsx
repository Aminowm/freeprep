'use client'
import { Canvas, useFrame, useThree } from '@react-three/fiber'
import { useEffect, useMemo, useRef, type RefObject } from 'react'
import * as THREE from 'three'
import { fold, onWing, sheetGeometry } from './fold'
import { fontsReady, gateTexture, letterTexture, patternTexture, signTexture, stampTexture } from './textures'

export type SceneProps = {
  /** Where the reader is: 0 desk, 1 goal, 2 exams, 3 courses, 4 check, 5 campus. */
  s: RefObject<number>
  letter: { dear: string; ask: string; dest: string; place: string }
  rtl: boolean
  gates: string[]
  stamps: { id: string; name: string; color: string }[]
  sign: string
  calm: boolean
  onReady: () => void
}

const WHITE = new THREE.Color('#ffffff')
const clamp = (x: number) => Math.min(1, Math.max(0, x))
const smooth = (x: number, a = 0, b = 1) => { const t = clamp((x - a) / (b - a)); return t * t * (3 - 2 * t) }
type V = [number, number, number]
const LAND = -204

/** The plane at each stop. */
const AT: V[] = [[0, 0.03, 0], [0, 0.03, 0], [0, 5, -34], [1.5, 8, -88], [-3, 15, -142], [0, 0.62, LAND]]
/** Camera position relative to the plane, then the point it looks at, relative to the plane. */
const CAM: V[] = [[1.3, 6.3, 5.4], [0.2, 6.4, 2.4], [1.5, 2.3, 8.4], [0.7, 5.3, 3.7], [4.2, 1.7, 6.4], [2.2, 3.4, 11.8]]
const LOOK: V[] = [[0, 0, -0.35], [0, 0, 0.1], [0, 0.45, -3.6], [0, 0, -0.1], [-0.4, 0.1, -1.2], [0, 2.1, -9]]
/** Nose up or down, bank, turn. */
const TILT: V[] = [[0, 0, 0.14], [0, 0, 0], [0.1, 0.05, 0], [0.12, -0.1, 0.12], [0.06, 0.34, 0.5], [0.02, 0, 0]]
const SKY = [['#7fc0ec', '#c4e5f8', '#e6f5fc'], ['#7fc0ec', '#c4e5f8', '#e6f5fc'], ['#3f8fde', '#8fc6f0', '#d3ecfa'], ['#2f7fd6', '#4f9ce2', '#6db1ea'], ['#3a6db8', '#b9bdd2', '#ffd3ae'], ['#4a6cae', '#f0a98a', '#ffd9ad']].map((r) => r.map((c) => new THREE.Color(c)))
const CLOUD = ['#ffffff', '#ffffff', '#ffffff', '#ffffff', '#fff0e2', '#ffdcc2'].map((c) => new THREE.Color(c))
const SHADE = ['#cfe6f6', '#cfe6f6', '#c2def4', '#b2d5f1', '#f4c9ac', '#eda886'].map((c) => new THREE.Color(c))
const BELOW = ['#a9cbe4', '#a9cbe4', '#a9cbe4', '#a9cbe4', '#d8b7a6', '#c9977f'].map((c) => new THREE.Color(c))
const SUN = ['#fff6e6', '#fff6e6', '#ffffff', '#ffffff', '#ffe0bd', '#ffb988'].map((c) => new THREE.Color(c))

function lerpKeys(out: THREE.Vector3, keys: V[], i: number, f: number) {
  const a = keys[i], b = keys[Math.min(5, i + 1)]
  return out.set(a[0] + (b[0] - a[0]) * f, a[1] + (b[1] - a[1]) * f, a[2] + (b[2] - a[2]) * f)
}

export default function Scene(props: SceneProps) {
  return (
    <Canvas dpr={[1, 1.75]} gl={{ antialias: true, powerPreference: 'high-performance' }} camera={{ fov: 34, near: 0.1, far: 420 }} flat aria-hidden="true" style={{ position: 'absolute', inset: 0 }}>
      <World {...props} />
    </Canvas>
  )
}

function World({ s: target, letter, rtl, gates, stamps, sign, calm, onReady }: SceneProps) {
  const { camera, scene, size, setDpr } = useThree()
  const s = useRef(target.current)
  const plane = useRef<THREE.Group>(null)
  const desk = useRef<THREE.Group>(null)
  const campus = useRef<THREE.Group>(null)
  const sun = useRef<THREE.DirectionalLight>(null)
  const hemi = useRef<THREE.HemisphereLight>(null)
  const pointer = useRef([0, 0])
  const far = useRef(1)
  const slow = useRef({ n: 0, t: 0, done: false })
  const geo = useMemo(sheetGeometry, [])
  const lastFold = useRef(-1)
  const front = useMemo(letterTexture, [])
  const back = useMemo(patternTexture, [])
  const board = useMemo(signTexture, [])
  const sky = useMemo(() => new THREE.ShaderMaterial({
    side: THREE.BackSide, depthWrite: false, fog: false,
    uniforms: { a: { value: new THREE.Color() }, b: { value: new THREE.Color() }, c: { value: new THREE.Color() } },
    vertexShader: 'varying vec3 d; void main(){ d = position; gl_Position = projectionMatrix * modelViewMatrix * vec4(position,1.); }',
    fragmentShader: 'varying vec3 d; uniform vec3 a,b,c; void main(){ float h = normalize(d).y; vec3 k = mix(c, b, smoothstep(-.06,.12,h)); k = mix(k, a, smoothstep(.08,.55,h)); gl_FragColor = vec4(k,1.);\n#include <colorspace_fragment>\n }',
  }), [])
  const dome = useRef<THREE.Mesh>(null)
  const cloudA = useMemo(() => new THREE.MeshBasicMaterial({ side: THREE.DoubleSide }), [])
  const cloudB = useMemo(() => new THREE.MeshBasicMaterial({ side: THREE.DoubleSide }), [])

  useEffect(() => { scene.fog = new THREE.Fog('#ffffff', 26, 120); return () => { scene.fog = null } }, [scene])
  useEffect(() => { let on = true; const go = () => on && front.draw({ ...letter, rtl }); go(); void fontsReady().then(go); return () => { on = false } }, [front, letter, rtl])
  useEffect(() => { let on = true; board.draw(sign); void fontsReady().then(() => on && board.draw(sign)); return () => { on = false } }, [board, sign])
  useEffect(() => {
    if (calm || !matchMedia('(pointer: fine)').matches) return
    const f = (e: PointerEvent) => { pointer.current = [(e.clientX / innerWidth) * 2 - 1, (e.clientY / innerHeight) * 2 - 1] }
    addEventListener('pointermove', f, { passive: true })
    return () => removeEventListener('pointermove', f)
  }, [calm])
  useEffect(() => {
    // On a wide screen the text takes one side, so the picture moves to the other. On a phone it moves up.
    const cam = camera as THREE.PerspectiveCamera
    const wide = size.width > 860
    const x = wide ? (rtl ? 1 : -1) * size.width * 0.2 : 0
    const y = wide ? 0 : size.height * 0.25
    far.current = wide ? 1 : 1.22
    cam.fov = wide ? 34 : 46
    cam.setViewOffset(size.width, size.height, x, y, size.width, size.height)
    cam.updateProjectionMatrix()
  }, [camera, size, rtl])
  useEffect(() => { onReady() }, [onReady])

  const tmp = useMemo(() => ({ p: new THREE.Vector3(), c: new THREE.Vector3(), l: new THREE.Vector3(), r: new THREE.Vector3(), look: new THREE.Vector3(), par: [0, 0] }), [])
  useFrame(({ clock }, dt) => {
    const d = Math.min(dt, 0.05)
    if (!slow.current.done && clock.elapsedTime > 2) { // Weak device: fewer pixels instead of a jerky flight.
      slow.current.n++; slow.current.t += dt
      if (slow.current.n === 60) { if (slow.current.t / 60 > 0.028) setDpr(1); slow.current.done = true }
    }
    s.current = calm ? Math.round(target.current) : s.current + (target.current - s.current) * (1 - Math.exp(-d * 4.5))
    const v = Math.min(5, Math.max(0, s.current))
    const i = Math.min(4, Math.floor(v)), f = v - i
    const time = calm ? 0 : clock.elapsedTime
    // Between the goal and the exams the sheet folds first and only then leaves the desk.
    const go = i === 1 ? smooth(f, 0.42, 1) ** 1.5 : smooth(f)
    const t = i < 1 ? 0 : i > 1 ? 1 : clamp(f / 0.55)
    if (t !== lastFold.current) { fold(geo, t); lastFold.current = t }
    const air = smooth(v, 1.45, 1.9) * (1 - smooth(v, 4.75, 5))
    lerpKeys(tmp.p, AT, i, go)
    if (i === 1) tmp.p.y += smooth(f, 0.25, 0.5) * 1.1 * (1 - go)
    tmp.p.x += Math.sin(time * 0.7) * 0.09 * air
    tmp.p.y += Math.sin(time * 1.1) * 0.1 * air
    lerpKeys(tmp.r, TILT, i, smooth(f))
    if (plane.current) {
      plane.current.position.copy(tmp.p)
      const dive = i === 4 ? -Math.sin(Math.PI * clamp(f)) * 0.22 : 0
      plane.current.rotation.set(tmp.r.x + dive + Math.sin(time * 1.1 + 1) * 0.02 * air, tmp.r.z, tmp.r.y + Math.sin(time * 0.7 + 0.6) * 0.05 * air, 'YXZ')
    }
    tmp.par[0] += (pointer.current[0] - tmp.par[0]) * (1 - Math.exp(-d * 3))
    tmp.par[1] += (pointer.current[1] - tmp.par[1]) * (1 - Math.exp(-d * 3))
    const cf = i === 1 ? smooth(f, 0.3, 1) : smooth(f)
    lerpKeys(tmp.c, CAM, i, cf).multiplyScalar(far.current).add(tmp.p)
    lerpKeys(tmp.l, LOOK, i, cf).add(tmp.p)
    camera.position.set(tmp.c.x + tmp.par[0] * 0.28, tmp.c.y - tmp.par[1] * 0.18, tmp.c.z)
    camera.lookAt(tmp.l)
    dome.current?.position.copy(camera.position)
    const u = sky.uniforms
    u.a.value.lerpColors(SKY[i][0], SKY[i + 1][0], f); u.b.value.lerpColors(SKY[i][1], SKY[i + 1][1], f); u.c.value.lerpColors(SKY[i][2], SKY[i + 1][2], f)
    ;(scene.fog as THREE.Fog | null)?.color.copy(u.b.value).lerp(u.c.value, 0.6)
    cloudA.color.lerpColors(CLOUD[i], CLOUD[i + 1], f)
    cloudB.color.lerpColors(SHADE[i], SHADE[i + 1], f)
    sun.current?.color.lerpColors(SUN[i], SUN[i + 1], f)
    if (sun.current) { sun.current.position.set(tmp.p.x + 5 - 9 * smooth(v, 3.4, 5), tmp.p.y + 9 - 4 * smooth(v, 3.4, 5), tmp.p.z + 6); sun.current.target.position.copy(tmp.p); sun.current.target.updateMatrixWorld() }
    if (hemi.current) { hemi.current.color.copy(u.b.value).lerp(WHITE, 0.6); hemi.current.groundColor.lerpColors(BELOW[i], BELOW[i + 1], f) }
    if (desk.current) desk.current.visible = v < 1.97
    if (campus.current) campus.current.visible = v > 4.2
  })

  return (
    <>
      <mesh ref={dome} material={sky} renderOrder={-1}><sphereGeometry args={[300, 24, 16]} /></mesh>
      <hemisphereLight ref={hemi} args={['#ffffff', '#a9cbe4', 2.15]} />
      <directionalLight ref={sun} intensity={1.75} />
      <group ref={plane}>
        <mesh geometry={geo}><meshLambertMaterial map={front.t} side={THREE.FrontSide} fog={false} /></mesh>
        <mesh geometry={geo}><meshLambertMaterial map={back} side={THREE.BackSide} fog={false} /></mesh>
        {stamps.slice(0, 5).map((x, i) => <WingStamp key={x.id} {...x} slot={i} s={s} calm={calm} />)}
      </group>
      <Desk refer={desk} />
      <Clouds a={cloudA} b={cloudB} calm={calm} />
      {gates.slice(0, 6).map((name, i, all) => <Gate key={name} name={name} i={i} f={0.32 + i * Math.min(0.2, 0.56 / Math.max(1, all.length - 1))} calm={calm} />)}
      <Campus refer={campus} sign={board.t} />
    </>
  )
}

const SLOTS: [1 | -1, number, number][] = [[1, 2.44, 0.4], [-1, 2.44, 0.4], [1, 1.96, 0.32], [-1, 1.96, 0.32], [1, 1.58, 0.25]]
function WingStamp({ id, name, color, slot, s, calm }: { id: string; name: string; color: string; slot: number; s: RefObject<number>; calm: boolean }) {
  const g = useRef<THREE.Group>(null)
  const inner = useRef<THREE.Mesh>(null)
  const born = useRef(0)
  const tex = useMemo(() => stampTexture(color, name, document.querySelector(`[data-stamp="${id}"] .art svg`)), [id, color, name])
  useEffect(() => () => tex.dispose(), [tex])
  const [side, along, w] = SLOTS[slot]
  useFrame((_, dt) => {
    if (!g.current || !inner.current) return
    const t = clamp((s.current - 1) / 0.55)
    g.current.visible = t > 0.95
    if (!g.current.visible) return
    onWing(g.current.matrix, side, along, t)
    // A new stamp comes down onto the wing and is pressed in.
    born.current = calm ? 1 : Math.min(1, born.current + dt / 0.45)
    const k = 1 - (1 - born.current) ** 3
    inner.current.position.y = (1 - k) * 0.9
    inner.current.scale.setScalar(1 + (1 - k) * 0.5)
    ;(inner.current.material as THREE.MeshLambertMaterial).opacity = Math.min(1, born.current * 2.5)
  })
  return <group ref={g} matrixAutoUpdate={false}><mesh ref={inner} rotation={[-Math.PI / 2, 0, 0]}><planeGeometry args={[w, w * 1.2]} /><meshLambertMaterial map={tex} transparent alphaTest={0.4} fog={false} polygonOffset polygonOffsetFactor={-2} /></mesh></group>
}

function Gate({ name, i, f, calm }: { name: string; i: number; f: number; calm: boolean }) {
  const m = useRef<THREE.Mesh>(null)
  const born = useRef(0)
  const tex = useMemo(() => gateTexture(name), [name])
  useEffect(() => { let on = true; void fontsReady().then(() => { if (on && m.current) { const x = gateTexture(name); const mat = m.current.material as THREE.MeshBasicMaterial; mat.map = x; mat.needsUpdate = true } }); return () => { on = false; tex.dispose() } }, [name, tex])
  const at: V = [AT[2][0] + (AT[3][0] - AT[2][0]) * f, AT[2][1] + (AT[3][1] - AT[2][1]) * f - 0.1, AT[2][2] + (AT[3][2] - AT[2][2]) * f]
  useFrame(({ clock }, dt) => {
    if (!m.current) return
    born.current = calm ? 1 : Math.min(1, born.current + dt / 0.7)
    const x = born.current
    m.current.scale.setScalar(Math.max(0.001, 1 - Math.exp(-6 * x) * Math.cos(9 * x)))
    m.current.rotation.z = calm ? 0 : Math.sin(clock.elapsedTime * 0.35 + i) * 0.12
  })
  return <mesh ref={m} position={at}><planeGeometry args={[7.4, 7.4]} /><meshBasicMaterial map={tex} alphaTest={0.5} side={THREE.DoubleSide} /></mesh>
}

const box = new THREE.BoxGeometry(1, 1, 1)
function Box({ at, size, color, turn }: { at: V; size: V; color: string; turn?: V }) {
  return <mesh geometry={box} position={at} scale={size} rotation={turn}><meshLambertMaterial color={color} /></mesh>
}

function Desk({ refer }: { refer: RefObject<THREE.Group | null> }) {
  const wide = useThree((s) => s.size.width > 860)
  const blob = useMemo(() => {
    const c = document.createElement('canvas'); c.width = c.height = 128
    const g = c.getContext('2d')!; const r = g.createRadialGradient(64, 64, 20, 64, 64, 64)
    r.addColorStop(0, 'rgba(16,36,58,.34)'); r.addColorStop(1, 'rgba(16,36,58,0)'); g.fillStyle = r; g.fillRect(0, 0, 128, 128)
    return new THREE.CanvasTexture(c)
  }, [])
  const Shadow = ({ at, size, turn = 0 }: { at: V; size: [number, number]; turn?: number }) => <mesh position={at} rotation={[-Math.PI / 2, 0, turn]}><planeGeometry args={size} /><meshBasicMaterial map={blob} transparent depthWrite={false} /></mesh>
  return (
    <group ref={refer}>
      <Box at={[0, -0.2, 0.6]} size={[22, 0.36, 9.4]} color="#8dbadb" />
      <Shadow at={[0.06, -0.012, 0.1]} size={[3, 4]} turn={0.14} />
      {/* Envelope under the letter */}
      <group position={[-0.75, 0, -1.5]} rotation={[0, 0.3, 0]}><Box at={[0, 0, 0]} size={[2.9, 0.016, 1.9]} color="#f3f8fd" /><Box at={[0, 0.012, -0.86]} size={[2.9, 0.008, 0.1]} color="#d9483b" /><Box at={[0, 0.012, 0.86]} size={[2.9, 0.008, 0.1]} color="#2b63ad" /></group>
      {/* Pencil */}
      <group position={[1.75, 0.09, 0.55]} rotation={[0, 0.32, 0]}>
        <mesh rotation={[Math.PI / 2, 0, 0]}><cylinderGeometry args={[0.08, 0.08, 2.1, 6]} /><meshLambertMaterial color="#ff6b3d" flatShading /></mesh>
        <mesh rotation={[-Math.PI / 2, 0, 0]} position={[0, 0, -1.19]}><coneGeometry args={[0.08, 0.28, 6]} /><meshLambertMaterial color="#f5dfc4" flatShading /></mesh>
        <mesh rotation={[Math.PI / 2, 0, 0]} position={[0, 0, 1.12]}><cylinderGeometry args={[0.082, 0.082, 0.16, 12]} /><meshLambertMaterial color="#d9483b" /></mesh>
      </group>
      <Shadow at={[1.8, -0.01, 0.62]} size={[0.7, 2.9]} turn={0.32} />
      {/* Rubber stamp. On a phone it would stand behind the logo. */}
      <group position={[-2.5, 0, -3]} visible={wide}><Shadow at={[0.1, -0.01, 0.08]} size={[1.7, 1.7]} />
        <mesh position={[0, 0.13, 0]}><cylinderGeometry args={[0.46, 0.46, 0.26, 28]} /><meshLambertMaterial color="#10243a" /></mesh>
        <mesh position={[0, 0.6, 0]}><cylinderGeometry args={[0.13, 0.2, 0.75, 20]} /><meshLambertMaterial color="#1f55a0" /></mesh>
        <mesh position={[0, 1.08, 0]}><sphereGeometry args={[0.25, 20, 14]} /><meshLambertMaterial color="#1f55a0" /></mesh></group>
      {/* Books */}
      <group position={[1.55, 0, -3.35]} rotation={[0, -0.18, 0]}><Shadow at={[0.1, -0.01, 0.1]} size={[3.3, 2.7]} />
        {(['#1f55a0', '#0f766e', '#d9483b', '#5b4b9a'] as const).map((c, i) => <group key={c} position={[(i % 2) * 0.12, 0.16 + i * 0.3, 0]} rotation={[0, (i - 1.5) * 0.09, 0]}><Box at={[0, 0, 0]} size={[2.1, 0.27, 1.5]} color={c} /><Box at={[0.05, 0, 0.03]} size={[2.06, 0.19, 1.5]} color="#fbfdff" /></group>)}</group>
      {/* Open window */}
      <group position={[0, 0, -5.4]}>
        <Box at={[0, 0.1, 0]} size={[13, 0.3, 0.7]} color="#fbfdff" /><Box at={[0, 6.6, 0]} size={[13, 0.3, 0.3]} color="#fbfdff" />
        <Box at={[-6.4, 3.3, 0]} size={[0.3, 6.6, 0.3]} color="#fbfdff" /><Box at={[6.4, 3.3, 0]} size={[0.3, 6.6, 0.3]} color="#fbfdff" />
        <group position={[-6.2, 0.3, 0.2]} rotation={[0, 1.15, 0]}><Box at={[-1.6, 0, 0]} size={[3.2, 0.2, 0.14]} color="#eef5fb" /><Box at={[-1.6, 3, 0]} size={[3.2, 0.14, 0.12]} color="#eef5fb" /><Box at={[-1.6, 6, 0]} size={[3.2, 0.2, 0.14]} color="#eef5fb" /><Box at={[-3.1, 3, 0]} size={[0.2, 6, 0.14]} color="#eef5fb" /></group>
        <group position={[6.2, 0.3, 0.2]} rotation={[0, -1.15, 0]}><Box at={[1.6, 0, 0]} size={[3.2, 0.2, 0.14]} color="#eef5fb" /><Box at={[1.6, 3, 0]} size={[3.2, 0.14, 0.12]} color="#eef5fb" /><Box at={[1.6, 6, 0]} size={[3.2, 0.2, 0.14]} color="#eef5fb" /><Box at={[3.1, 3, 0]} size={[0.2, 6, 0.14]} color="#eef5fb" /></group>
      </group>
    </group>
  )
}

/** Clouds cut from paper: a flat base, round tops and a darker sheet behind. */
function cloudShape(bumps: number[]) {
  const s = new THREE.Shape()
  const w = bumps.reduce((a, r) => a + r * 1.5, 0)
  let x = -w / 2
  s.moveTo(x, 0)
  for (const r of bumps) { const c = x + r * 0.75; s.absarc(c, r * 0.35, r, Math.PI * 1.05, -Math.PI * 0.05, true); x += r * 1.5 }
  s.lineTo(x, 0); s.closePath()
  return new THREE.ShapeGeometry(s, 10)
}
function seeded(seed: number) { return () => { seed = (seed * 16807) % 2147483647; return seed / 2147483647 } }

function Clouds({ a, b, calm }: { a: THREE.Material; b: THREE.Material; calm: boolean }) {
  const shapes = useMemo(() => [cloudShape([0.7, 1.2, 0.9, 0.55]), cloudShape([0.5, 0.8, 1.3, 1, 0.6]), cloudShape([0.6, 1, 0.7])], [])
  const list = useMemo(() => {
    const r = seeded(77)
    const out: { p: V; k: number; v: number; lean?: number }[] = []
    for (let i = 0; i < 26; i++) { const side = i % 2 ? 1 : -1; out.push({ p: [side * (7 + r() * 20), -1 + r() * 15, -14 - i * 5.2 - r() * 3], k: 1.2 + r() * 1.8, v: i % 3 }) } // beside the way
    for (let i = 0; i < 30; i++) out.push({ p: [-38 + (i % 6) * 15 + r() * 7, 7.4 + r() * 1.4 - Math.floor(i / 6) * 0.1, -148 - Math.floor(i / 6) * 9 - r() * 4], k: 2.4 + r() * 1.8, v: i % 3 }) // sea of clouds under the fourth stop
    for (let i = 0; i < 9; i++) out.push({ p: [-15 + (i % 3) * 11 + r() * 5, -2 - r() * 4, -92 - Math.floor(i / 3) * 6 - r() * 3], k: 1.3 + r() * 1.3, v: i % 3, lean: -0.95 }) // under the plane while stamps are chosen
    for (let i = 0; i < 9; i++) out.push({ p: [(r() - 0.5) * 90, 17 + r() * 12, LAND - 46 - r() * 16], k: 2.5 + r() * 2, v: i % 3 }) // evening sky
    for (let i = 0; i < 6; i++) out.push({ p: [-19 + i * 7.6 + r() * 2, 0.5 + r() * 6, -24 - r() * 8], k: 1.1 + r() * 0.9, v: i % 3 }) // behind the window
    return out
  }, [])
  const refs = useRef<(THREE.InstancedMesh | null)[]>([])
  const m = useMemo(() => new THREE.Matrix4(), [])
  const size = useMemo(() => new THREE.Vector3(), [])
  const place = (time: number) => {
    const n = [0, 0, 0]
    list.forEach((c, i) => {
      const x = c.p[0] + Math.sin(time * 0.05 + i) * 1.4, j = n[c.v]++
      refs.current[c.v]?.setMatrixAt(j, m.makeRotationX(c.lean ?? 0).scale(size.set(c.k, c.k, 1)).setPosition(x, c.p[1], c.p[2]))
      refs.current[c.v + 3]?.setMatrixAt(j, m.makeRotationX(c.lean ?? 0).scale(size.set(c.k * 1.12, c.k * 1.12, 1)).setPosition(x + c.k * 0.35, c.p[1] + c.k * (c.lean ? -0.3 : 0.12), c.p[2] - 0.35))
    })
    for (const r of refs.current) if (r) r.instanceMatrix.needsUpdate = true
  }
  useEffect(() => { place(0) }) // eslint-disable-line react-hooks/exhaustive-deps
  useFrame(({ clock }) => { if (!calm) place(clock.elapsedTime) })
  return <>{[0, 1, 2, 3, 4, 5].map((i) => <instancedMesh key={i} ref={(x) => { refs.current[i] = x }} args={[shapes[i % 3], i < 3 ? a : b, list.filter((c) => c.v === i % 3).length]} frustumCulled={false} />)}</>
}

function Campus({ refer, sign }: { refer: RefObject<THREE.Group | null>; sign: THREE.Texture }) {
  const roof = useMemo(() => { const s = new THREE.Shape(); s.moveTo(-1, 0); s.lineTo(1, 0); s.lineTo(0, 1); s.closePath(); return new THREE.ExtrudeGeometry(s, { depth: 1, bevelEnabled: false }) }, [])
  const hill = useMemo(() => [0, 1].map((k) => { const s = new THREE.Shape(); s.moveTo(-90, -6); for (let x = -90; x <= 90; x += 3) s.lineTo(x, 4.5 + k * 3 + Math.sin(x * 0.07 + k * 2) * 2.4 + Math.sin(x * 0.17 + k) * 1.1); s.lineTo(90, -6); return new THREE.ShapeGeometry(s) }), [])
  const trees = useMemo(() => { const r = seeded(5); return Array.from({ length: 22 }, (_, i) => ({ x: (i % 2 ? 1 : -1) * (4.2 + r() * 15), z: 3 - r() * 11 + (i < 8 ? 4 : 0), k: 0.8 + r() * 0.8 })).filter((t) => t.z > -1.5 || Math.abs(t.x) > 14) }, [])
  const Roof = ({ at, size, color }: { at: V; size: V; color: string }) => <mesh geometry={roof} position={at} scale={size}><meshLambertMaterial color={color} /></mesh>
  const wall = '#fbf1e4', trim = '#ffffff', tile = '#b9503c'
  const windows: V[] = []
  for (const side of [-1, 1]) for (let i = 0; i < 4; i++) for (const y of [1.1, 2.5]) windows.push([side * (6.6 + i * 1.7), y, -3.68])
  return (
    <group ref={refer} position={[0, 0, LAND - 10]}>
      <mesh rotation={[-Math.PI / 2, 0, 0]} position={[0, -0.02, 6]}><planeGeometry args={[180, 70]} /><meshLambertMaterial color="#5f9c7f" /></mesh>
      <mesh rotation={[-Math.PI / 2, 0, 0]} position={[0, 0, 11]}><planeGeometry args={[3.4, 26]} /><meshLambertMaterial color="#f3e2cf" /></mesh>
      <mesh position={[-15, 9.5, -52]}><circleGeometry args={[6.5, 48]} /><meshBasicMaterial color="#fff1d0" fog={false} /></mesh>
      <mesh geometry={hill[1]} position={[4, 0, -40]}><meshBasicMaterial color="#c98a86" /></mesh>
      <mesh geometry={hill[0]} position={[0, 0, -28]}><meshBasicMaterial color="#8f8f86" /></mesh>
      {/* Steps, columns, front */}
      {[0, 1, 2].map((i) => <Box key={i} at={[0, 0.12 + i * 0.2, -0.7 - i * 0.45]} size={[8.4 - i * 0.5, 0.24, 2.4]} color={trim} />)}
      <Box at={[0, 2.5, -5]} size={[9, 4.4, 4.4]} color={wall} />
      {[-3.1, -1.86, -0.62, 0.62, 1.86, 3.1].map((x) => <mesh key={x} position={[x, 2.2, -1.75]}><cylinderGeometry args={[0.22, 0.26, 3.3, 16]} /><meshLambertMaterial color={trim} /></mesh>)}
      <Box at={[0, 4.2, -2.1]} size={[7.6, 0.75, 1.7]} color={trim} />
      <mesh position={[0, 4.2, -1.24]}><planeGeometry args={[5.6, 0.7]} /><meshLambertMaterial map={sign} /></mesh>
      <Roof at={[0, 4.57, -3]} size={[4, 1.5, 1.8]} color={trim} />
      <Roof at={[0, 4.7, -7.2]} size={[4.7, 1.7, 4.3]} color={tile} />
      <Box at={[0, 1.7, -2.76]} size={[1.3, 2.3, 0.1]} color="#8a4a2c" />
      {/* Tower */}
      <Box at={[0, 7.4, -5.6]} size={[2.3, 5.6, 2.3]} color={wall} /><Box at={[0, 10.2, -5.6]} size={[2.7, 0.3, 2.7]} color={trim} />
      <mesh position={[0, 11.7, -5.6]} rotation={[0, Math.PI / 4, 0]}><coneGeometry args={[1.8, 2.8, 4]} /><meshLambertMaterial color={tile} flatShading /></mesh>
      <mesh position={[0, 8.9, -4.43]}><circleGeometry args={[0.78, 32]} /><meshBasicMaterial color="#fffaf0" /></mesh>
      <Box at={[0, 9.12, -4.4]} size={[0.07, 0.5, 0.02]} color="#10243a" /><Box at={[0.16, 8.86, -4.4]} size={[0.36, 0.07, 0.02]} color="#10243a" />
      {/* Side wings */}
      {[-1, 1].map((x) => <group key={x}><Box at={[x * 9.1, 1.8, -5.4]} size={[8.4, 3.6, 3.4]} color={wall} /><Roof at={[x * 9.1, 3.6, -7.3]} size={[4.5, 1.4, 3.8]} color={tile} /></group>)}
      {windows.map((w, i) => <mesh key={i} position={w}><planeGeometry args={[0.72, 0.95]} /><meshBasicMaterial color={i % 3 === 1 ? '#9fb3c9' : '#ffdf9a'} /></mesh>)}
      {trees.map((t, i) => <group key={i} position={[t.x, 0, t.z]} scale={t.k}><mesh position={[0, 0.5, 0]}><cylinderGeometry args={[0.09, 0.12, 1, 7]} /><meshLambertMaterial color="#7d5236" /></mesh><mesh position={[0, 1.7, 0]}><icosahedronGeometry args={[1, 1]} /><meshLambertMaterial color={i % 3 ? '#3f8468' : '#d97b3f'} flatShading /></mesh></group>)}
    </group>
  )
}
