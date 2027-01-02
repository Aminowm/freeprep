const line = (formula: string) => formula.trim().replace(/\s*\n\s*/g, ' ')

/** AI models write formulas, headings and lists in several ways. The pages read only one, see Rich. */
export const tidy = (text: string) => text
  .replace(/\\\[([\s\S]*?)\\\]/g, (_, f: string) => '\n$$' + line(f) + '$$\n')
  .replace(/\\\(([\s\S]*?)\\\)/g, (_, f: string) => '$' + line(f) + '$')
  .replace(/[ \t]+$/gm, '')
  .replace(/^#{1,6} +(.+)$/gm, (_, h: string) => '**' + h.replace(/\*\*/g, '') + '**')
  .replace(/^(-{3,}|\*{3,})$/gm, '')
  .replace(/^[*•] +/gm, '- ')
