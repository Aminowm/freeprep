import * as THREE from 'three'

/**
 * A sheet that folds into a paper plane.
 * The nose is the middle of the top edge, and every crease of a dart goes through it.
 * So each half of the sheet splits into eight sectors of 11.25 degrees, and a fold is a turn of some sectors about a crease.
 */
export const H = 2.83
const STEP = Math.PI / 16
const edge = (a: number): [number, number] => (Math.tan(a) <= 1 / H ? [H * Math.tan(a), H] : [1, a > 1.57 ? 0 : 1 / Math.tan(a)])
const LAYER = [0, 0, 3, 3, 2, 2, 1, 1]
const GAP = 0.006
/** Lowers the plane as it folds, so it turns about its middle. */
const KEEL = 0.22

const flat: number[] = [] // x, z, sector, side
const uv: number[] = []
for (const side of [1, -1]) {
  for (let k = 0; k < 8; k++) {
    const a = k * STEP, b = a + STEP, corner = Math.atan(1 / H)
    const pts: [number, number][] = [[0, 0], edge(a), ...(corner > a + 1e-6 && corner < b - 1e-6 ? [[1, H] as [number, number]] : []), edge(b)]
    for (let i = 1; i + 1 < pts.length; i++) {
      // Winding keeps the written side facing up on both halves.
      const tri = side > 0 ? [pts[0], pts[i], pts[i + 1]] : [pts[0], pts[i + 1], pts[i]]
      for (const [x, z] of tri) { flat.push(x, z, k, side); uv.push((side * x + 1) / 2, 1 - z / H) }
    }
  }
}
const COUNT = flat.length / 4

export function sheetGeometry() {
  const g = new THREE.BufferGeometry()
  g.setAttribute('position', new THREE.BufferAttribute(new Float32Array(COUNT * 3), 3).setUsage(THREE.DynamicDrawUsage))
  g.setAttribute('uv', new THREE.BufferAttribute(new Float32Array(uv), 2))
  fold(g, 0)
  g.boundingSphere = new THREE.Sphere(new THREE.Vector3(), 3)
  return g
}

const ease = (t: number, a: number, b: number) => { const x = Math.min(1, Math.max(0, (t - a) / (b - a))); return x * x * (3 - 2 * x) }
const v = new THREE.Vector3()
function turn(p: THREE.Vector3, axis: number, angle: number) {
  p.applyAxisAngle(v.set(Math.sin(axis), 0, Math.cos(axis)), angle)
}
export function angles(t: number) {
  return { f1: ease(t, 0, 0.36) * Math.PI, f2: ease(t, 0.28, 0.62) * Math.PI, wing: ease(t, 0.68, 1) * 1.33, down: ease(t, 0.55, 0.86) * 1.42 }
}

const p = new THREE.Vector3()
/** t from 0, a letter, to 1, a plane. */
export function fold(g: THREE.BufferGeometry, t: number) {
  const { f1, f2, wing, down } = angles(t)
  const pos = g.attributes.position as THREE.BufferAttribute
  for (let i = 0; i < COUNT; i++) {
    const k = flat[i * 4 + 2], side = flat[i * 4 + 3]
    p.set(flat[i * 4], 0, flat[i * 4 + 1])
    if (k >= 4) turn(p, 4 * STEP, f1)
    if (k >= 2 && k <= 5) turn(p, 2 * STEP, f2)
    p.y += LAYER[k] * GAP * ease(t, 0, 0.6)
    if (k === 1 || k === 2 || k === 5 || k === 6) turn(p, STEP, -wing)
    // Both halves rise from the keel, and the wings turn back down to level.
    const x = p.x * Math.cos(down) - p.y * Math.sin(down)
    pos.setXYZ(i, side * x, p.x * Math.sin(down) + p.y * Math.cos(down) - KEEL * down, p.z - H / 2)
  }
  pos.needsUpdate = true
  g.computeVertexNormals()
}

const m = new THREE.Matrix4()
/** Places a small flat thing on a wing: `along` is the distance from the nose. */
export function onWing(out: THREE.Matrix4, side: 1 | -1, along: number, t: number) {
  const { wing, down } = angles(t)
  out.makeTranslation(0, -KEEL * down, -H / 2)
  out.multiply(m.makeRotationZ(side * down))
  out.multiply(m.makeRotationAxis(v.set(side * Math.sin(STEP), 0, Math.cos(STEP)), -side * wing))
  return out.multiply(m.makeTranslation(side * along * Math.tan(STEP * 1.5), GAP * 5.5, along))
}
