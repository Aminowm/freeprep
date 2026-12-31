// Checks the built data: node scripts/check.mjs
// Every question has a possible answer, a real topic and an explanation; every translation has every string.
import fs from 'node:fs'

const read = (p) => JSON.parse(fs.readFileSync(new URL(`../${p}`, import.meta.url), 'utf8'))
const exists = (p) => fs.existsSync(new URL(`../${p}`, import.meta.url))
const bad = []
const need = (ok, text) => { if (!ok) bad.push(text) }

const exams = read('src/data/catalog.json')
let questions = 0, videos = 0
const ids = new Set()
for (const e of exams) {
  const topics = new Set(e.units.flatMap((u, i) => u.topics.map((_, j) => `${i + 1}.${j + 1}`)))
  const units = new Set(e.units.map((_, i) => String(i + 1)))
  need(!ids.has(e.id), `${e.id}: listed twice`)
  ids.add(e.id)

  for (const [key, list] of Object.entries(read(`public/data/videos/${e.id}.json`))) {
    need(key === '*' || units.has(key) || topics.has(key), `${e.id}: video for unknown topic ${key}`)
    for (const v of list) {
      videos++
      need(v.title && v.lang && (/^[\w-]{11}$/.test(v.id) || (v.id === '' && v.list)), `${e.id} ${key}: bad video ${JSON.stringify(v)}`)
    }
  }
  if (!e.deep) continue
  const { items, passages, mock } = read(`public/data/q/${e.id}.json`)
  const notes = read(`public/data/notes/${e.id}.json`)
  const mine = new Map(items.map((q) => [q.id, q]))
  need(mine.size === items.length, `${e.id}: two questions share an id`)
  for (const t of topics) need(notes[t], `${e.id} ${t}: no notes`)
  for (const q of items) {
    questions++
    const at = `${q.id}:`
    const inside = (n, list) => Number.isInteger(n) && n >= 0 && n < list.length
    need(topics.has(q.t), `${at} unknown topic ${q.t}`)
    need(q.s && q.e, `${at} no text or explanation`)
    need([1, 2, 3].includes(q.d), `${at} bad difficulty`)
    need(!q.p || passages[q.p], `${at} passage ${q.p} is missing`)
    if (q.c) need(new Set(q.c).size === q.c.length, `${at} two choices are the same`)
    if (q.k === 'mc') need(inside(q.a, q.c), `${at} answer is not among the choices`)
    else if (q.k === 'multi') need(q.a.length && q.a.every((a) => inside(a, q.c)), `${at} answers are not among the choices`)
    else if (q.k === 'match') need(q.a.length === q.l.length && q.a.every((a) => inside(a, q.c)), `${at} pairs do not fit`)
    else need(q.a.length && q.a.every(Boolean), `${at} no answer`)
  }
  for (const m of mock) {
    need(new Set(m.ids).size === m.ids.length, `${e.id}: a question repeats in ${m.title}`)
    for (const id of m.ids) need(mine.get(id)?.m, `${e.id}: ${id} in ${m.title} is missing or not kept for the mock`)
  }
}

const holes = (s) => (s.match(/{\w+}/g) ?? []).sort().join()
const en = read('src/i18n/en.json')
const files = fs.readdirSync(new URL('../src/i18n', import.meta.url)).filter((f) => f.endsWith('.json'))
for (const f of files) {
  const d = read(`src/i18n/${f}`)
  for (const k in en) need(d[k] && holes(d[k]) === holes(en[k]), `${f}: ${k}`)
  for (const k in d) need(k in en, `${f}: extra string ${k}`)
  need(exists(`public/data/career/${f}`), `${f}: no career data`)
}

if (bad.length) {
  console.error(bad.join('\n'))
  process.exit(1)
}
console.log(`${exams.length} courses, ${questions} questions, ${videos} videos, ${files.length} languages: no problems`)
