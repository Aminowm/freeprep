'use client'
import 'katex/dist/katex.min.css'
import katex from 'katex'
import { Fragment, memo, type ReactNode } from 'react'

const cache = new Map<string, string>()
function tex(src: string, block: boolean) {
  const key = (block ? 'b' : 'i') + src
  let html = cache.get(key)
  if (!html) {
    html = katex.renderToString(src, { displayMode: block, throwOnError: false, strict: false })
    cache.set(key, html)
  }
  return html
}

/** Inline markup: `code`, $formula$, **bold**, *italic*, <u>underlined</u>, \$ for a dollar sign. */
export function inline(src: string): ReactNode[] {
  const out: ReactNode[] = []
  const re = /`([^`\n]+)`|\\\$|\$([^$]+)\$|\*\*(.+?)\*\*|\*([^*\n]+)\*|<u>(.+?)<\/u>/gs
  let at = 0
  for (const m of src.matchAll(re)) {
    if (m.index > at) out.push(src.slice(at, m.index))
    at = m.index + m[0].length
    const k = out.length
    if (m[0] === '\\$') out.push('$')
    else if (m[1] !== undefined) out.push(<code key={k} dir="ltr">{m[1]}</code>)
    else if (m[2] !== undefined) out.push(<span key={k} dir="ltr" className={m[2].length < 16 ? 'keep' : undefined} dangerouslySetInnerHTML={{ __html: tex(m[2], false) }} />)
    else if (m[3] !== undefined) out.push(<strong key={k}>{inline(m[3])}</strong>)
    else if (m[4] !== undefined) out.push(<em key={k}>{inline(m[4])}</em>)
    else out.push(<u key={k}>{inline(m[5])}</u>)
  }
  if (at < src.length) out.push(src.slice(at))
  return out
}

function lines(src: string) {
  return src.split('\n').map((l, i) => <Fragment key={i}>{i > 0 && <br />}{inline(l)}</Fragment>)
}
/** Splits table cells on "|" but not inside $...$ or `...`. */
function cells(row: string) {
  const out = ['']
  let math = false
  for (const ch of row.trim().replace(/^\|/, '').replace(/\|$/, '')) {
    if (ch === '$' || ch === '`') math = !math
    if (ch === '|' && !math) out.push('')
    else out[out.length - 1] += ch
  }
  return out.map((c) => c.trim())
}

/** A choice: one line of text, or a program between lines of three backticks. */
export function Choice({ text }: { text: string }) {
  return text.startsWith('```') ? <Code text={text} /> : <>{inline(text)}</>
}
function Code({ text }: { text: string }) {
  return <code className="code" dir="ltr">{text.replace(/^```\w*\n/, '').replace(/\n?```$/, '')}</code>
}

export const Rich = memo(function Rich({ text, className = '', labels }: { text: string; className?: string; labels?: { example: string; careful: string } }) {
  const blocks = text.trim().split(/(```\w*\n[\s\S]*?```)/).flatMap((p) => p.startsWith('```') ? [p] : p.replace(/\n?(\$\$[\s\S]+?\$\$)\n?/g, '\n\n$1\n\n').split(/\n{2,}/).map((b) => b.trim())).filter(Boolean)
  return (
    <div className={`rich ${className}`} dir="auto">
      {blocks.map((b, i) => {
        if (b.startsWith('```')) return <pre key={i} className="code" dir="ltr" tabIndex={0}>{b.replace(/^```\w*\n/, '').replace(/\n?```$/, '')}</pre>
        // Formulas set side by side go under each other on a narrow screen.
        if (b.startsWith('$$')) return <div key={i} className="katex-row" dir="ltr">{b.slice(2, -2).split(/\\q?quad/).map((f, n) => <div key={n} className="katex-block" dangerouslySetInnerHTML={{ __html: tex(f, true) }} />)}</div>
        const rows = b.split('\n')
        if (rows[0].startsWith('|') && rows.length > 1) {
          const [head, , ...body] = rows
          return (
            <div key={i} className="scroll">
              <table>
                <thead><tr>{cells(head).map((c, j) => <th key={j} scope="col">{inline(c)}</th>)}</tr></thead>
                <tbody>{body.map((r, k) => <tr key={k}>{cells(r).map((c, j) => <td key={j}>{inline(c)}</td>)}</tr>)}</tbody>
              </table>
            </div>
          )
        }
        if (rows.every((r) => r.startsWith('- '))) return <ul key={i}>{rows.map((r, k) => <li key={k}>{inline(r.slice(2))}</li>)}</ul>
        if (rows.length > 1 && rows.every((r) => /^\d+\. /.test(r))) return <ol key={i} start={parseInt(rows[0])}>{rows.map((r, k) => <li key={k}>{inline(r.replace(/^\d+\. /, ''))}</li>)}</ol>
        if (labels && b.startsWith('? ')) return <div key={i} className="aside"><b className="tag">{labels.example}</b>{lines(b.slice(2))}</div>
        if (labels && b.startsWith('! ')) return <div key={i} className="aside warn"><b className="tag">{labels.careful}</b>{lines(b.slice(2))}</div>
        return <p key={i}>{lines(b)}</p>
      })}
    </div>
  )
})
