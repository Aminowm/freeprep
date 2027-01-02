// Checks the built data: node scripts/check.mjs
// Every question has a possible answer, a real topic and an explanation; every translation has every string.
import fs from 'node:fs'
import katex from 'katex'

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
  const notes = read(`public/data/notes/${e.id}.json`)
  for (const t of topics) need(notes[t], `${e.id} ${t}: no notes`)
  if (e.ref) {
    const text = read(`public/data/ref/${e.id}.json`).text, formula = /\$\$([\s\S]+?)\$\$|\$([^$\n]+)\$/g
    for (const f of text.matchAll(formula)) { try { katex.renderToString(f[1] ?? f[2], { throwOnError: true, strict: false }) } catch (x) { need(false, `${e.id} sheet: ${x.message}`) } }
    need(!/[$\\{}]/.test(text.replace(formula, '').replace(/`[^`]*`/g, '')), `${e.id} sheet: a formula is not closed`)
  }
  for (const tail of e.kk && exists(`public/data/q/${e.id}/1.1.kk.json`) ? ['.json', '.kk.json'] : ['.json']) {
    const seen = new Set()
    for (const t of topics) {
      const { items, passages } = read(`public/data/q/${e.id}/${t}${tail}`)
      for (const q of items) question(q, `${e.id}${tail} ${q.id}`, topics, passages, seen)
    }
    for (let n = 1; n <= e.levels.length; n++) {
      const { d, parts, passages } = read(`public/data/mock/${e.id}/${n}${tail}`)
      const own = new Set()
      need(d === e.levels[n - 1] && parts.length === e.parts.length, `${e.id} mock ${n}: does not match the catalog`)
      parts.forEach((p, i) => {
        need(p.items.length === e.parts[i].n && p.minutes === e.parts[i].minutes, `${e.id} mock ${n}: part ${i + 1} does not match the catalog`)
        for (const q of p.items) question(q, `${e.id}${tail} mock ${n} ${q.id}`, topics, passages, own)
      })
    }
  }
}

function question(q, at, topics, passages, seen) {
  questions++
  const inside = (n, list) => Number.isInteger(n) && n >= 0 && n < list.length
  need(!seen.has(q.id), `${at}: two questions share an id`)
  seen.add(q.id)
  need(topics.has(q.t), `${at}: unknown topic ${q.t}`)
  need(q.s && q.e, `${at}: no text or explanation`)
  need([1, 2, 3].includes(q.d), `${at}: bad difficulty`)
  need(!q.p || passages[q.p], `${at}: passage ${q.p} is missing`)
  if (q.g?.m) need(q.g.m.every((x) => x.length === q.g.m[0].length && /^[.#]+$/.test(x)) && [q.g.r, q.g.q ?? q.g.r].every(([r, c]) => q.g.m[r]?.[c] === '.') && inside(q.g.r[2], [0, 1, 2, 3]), `${at}: the robot does not stand on a free square`)
  else if (q.g?.n) need(q.g.e.every(([a, b]) => a !== b && inside(a, q.g.n) && inside(b, q.g.n)), `${at}: a connection leads nowhere`)
  else if (q.g) need(q.g.x[0] < q.g.x[1] && q.g.y[0] < q.g.y[1], `${at}: the axes of the graph are wrong`)
  if (q.c) need(new Set(q.c).size === q.c.length, `${at}: two choices are the same`)
  if (q.k === 'mc') need(inside(q.a, q.c), `${at}: answer is not among the choices`)
  else if (q.k === 'multi') need(q.a.length && q.a.every((a) => inside(a, q.c)), `${at}: answers are not among the choices`)
  else if (q.k === 'match') need(q.a.length === q.l.length && q.a.every((a) => inside(a, q.c)), `${at}: pairs do not fit`)
  else need(q.a.length && q.a.every(Boolean), `${at}: no answer`)
  for (const raw of [q.s, q.e, ...(q.c ?? []), ...(q.l ?? [])]) {
    // Programs between backquotes are shown as they are.
    const text = raw.replace(/```\w*\n[\s\S]*?\n```|`[^`\n]+`/g, 'code')
    need(!text.includes('`'), `${at}: a backquote is not closed: ${raw}`)
    const plain = text.replace(/\\\$/g, '').replace(/\$\$([\s\S]+?)\$\$/g, (_, f) => { need(!/\$|[а-яә]{4}/i.test(f), `${at}: two formulas run together: ${text}`); return `$${f}$` })
    const bits = plain.split('$')
    for (let i = 0; i < bits.length; i += 2) need(!/\\[a-zA-Z]|[\^_]\{/.test(bits[i]), `${at}: a formula is outside of $: ${text}`)
    need(bits.length % 2, `${at}: a formula is not closed: ${text}`)
    for (let i = 1; i < bits.length; i += 2) {
      try { katex.renderToString(bits[i].replace(/\\([tc])g\b/g, '\\tan').replace(/\\arc(c?)tg\b/g, '\\arctan'), { throwOnError: true, strict: false }) } catch (x) { need(false, `${at}: ${x.message}`) }
    }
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
