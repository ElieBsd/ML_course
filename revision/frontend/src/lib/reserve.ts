/** Reserved finals (SPEC §5.6): kept unseen for mock exams, hidden everywhere until lifted in Settings. */

/** New reserved-year list after switching `year` on or off (sorted, no duplicates). */
export function toggleReserved(years: number[], year: number, on: boolean): number[] {
  const set = new Set(years)
  if (on) set.add(year)
  else set.delete(year)
  return [...set].sort((a, b) => a - b)
}

/** Banner text for Browse / Sheet, or null when nothing is reserved. */
export function reservedNote(years: number[] | undefined): string | null {
  if (!years || years.length === 0) return null
  const list = years.length === 1 ? String(years[0]) : `${years.slice(0, -1).join(', ')} and ${years[years.length - 1]}`
  return `Final${years.length > 1 ? 's' : ''} ${list} hidden (kept for mock exams).`
}
