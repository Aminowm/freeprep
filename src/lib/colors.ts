/** Stamp colours. Each holds white drawings at 4.5:1 or better. */
const track: Record<string, string> = {
  SAT: '#2b63ad', ACT: '#3b5b7d', IELTS: '#0f766e', TOEFL: '#1f6f8b', DET: '#4d7a1f', TOPIK: '#b3344a', CSCA: '#b3432a', HSK: '#9c2f2f', JLPT: '#a83a66',
  ENT: '#0b7285', UK: '#3f4f9e', DE: '#8a5a12', FR: '#4457a8', IT: '#2e7450',
}
const ap: Record<string, string> = {
  integral: '#5b4b9a', parabola: '#5b4b9a', bell: '#5b4b9a', code: '#3f5a73', leaf: '#2e7450', hexagon: '#a34a1c', atom: '#8c3f7d', mind: '#a83a66', globe: '#1f6f8b',
  column: '#84561f', curve: '#22705e', quote: '#4457a8', brush: '#a83e3e', note: '#7a4a9c', hanzi: '#9c2f2f', kana: '#a83a66', scales: '#4b5f2a',
}
export const stampColor = (e: { track: string; glyph: string }) => (e.track === 'AP' ? (ap[e.glyph] ?? '#5b4b9a') : (track[e.track] ?? '#2b63ad'))
