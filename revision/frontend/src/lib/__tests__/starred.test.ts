import { describe, expect, it } from 'vitest'
import type { CardSummary } from '../../api/types'
import { countBy, matchesStarFilter, starredItems } from '../starred'

const card = (id: string, lecture: string, themes: string[], item: Partial<CardSummary['items'][number]> = {}) =>
  ({
    id,
    lecture,
    themes,
    active: true,
    items: [{ item_id: id, state: 'review', due_utc: null, suspended: false, starred: true, ...item }],
  }) as unknown as CardSummary

const cards = [
  card('a', '03d', ['ridge', 'regularization']),
  card('b', '03d', ['lasso']),
  card('c', '04a', ['regularization'], { starred: false }),
]

describe('starred filters', () => {
  it('matches any theme AND any lecture, like the server queue', () => {
    const ids = (themes: string[], lectures: string[] = []) =>
      cards.filter((c) => matchesStarFilter(c, { themes, lectures })).map((c) => c.id)
    expect(ids([])).toEqual(['a', 'b', 'c'])
    expect(ids(['ridge', 'lasso'])).toEqual(['a', 'b'])
    expect(ids(['regularization'], ['03d'])).toEqual(['a'])
  })
  it('counts a card in each of its themes, and only what a session would show', () => {
    expect(countBy(cards, (c) => c.themes).get('regularization')).toBe(2)
    expect(starredItems(cards)).toBe(2) // c was just unstarred
    expect(starredItems([card('d', '01a', [], { suspended: true })])).toBe(0)
  })
})
