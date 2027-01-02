import type { CardSummary } from '../api/types'

export interface StarFilter {
  themes: string[]
  lectures: string[]
}

/** Same rule as the server's queue filter: any of the themes AND any of the lectures (empty = all). */
export const matchesStarFilter = (c: CardSummary, f: StarFilter) =>
  (!f.themes.length || c.themes.some((t) => f.themes.includes(t))) &&
  (!f.lectures.length || f.lectures.includes(c.lecture))

/** Items a Starred session would show: starred, active card, not suspended. */
export const starredItems = (cards: CardSummary[]) =>
  cards.reduce((n, c) => n + (c.active ? c.items.filter((i) => i.starred && !i.suspended).length : 0), 0)

/** Number of cards per key (a card with two themes counts in both). */
export function countBy(cards: CardSummary[], keys: (c: CardSummary) => string[]): Map<string, number> {
  const out = new Map<string, number>()
  for (const c of cards) for (const k of keys(c)) out.set(k, (out.get(k) ?? 0) + 1)
  return out
}
