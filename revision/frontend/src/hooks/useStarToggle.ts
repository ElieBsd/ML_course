import type { Dispatch, SetStateAction } from 'react'
import { api } from '../api/client'
import type { CardSummary } from '../api/types'
import { useApp } from '../AppContext'

/** Star or unstar every item of a card (one item per card since the tf/mcq-only rules). The row stays
 * listed until the next reload, so an unstar in a starred list can be undone with a second tap. */
export function useStarToggle<T extends { cards: CardSummary[] }>(setData: Dispatch<SetStateAction<T | null>>) {
  const { toast } = useApp()
  return async (c: CardSummary) => {
    const next = !c.items.some((i) => i.starred)
    const patch = (on: boolean) =>
      setData(
        (d) =>
          d && {
            ...d,
            cards: d.cards.map((x) => (x.id === c.id ? { ...x, items: x.items.map((i) => ({ ...i, starred: on })) } : x)),
          },
      )
    patch(next)
    try {
      await Promise.all(c.items.map((i) => api.star(i.item_id, next)))
    } catch (e) {
      patch(!next)
      toast((e as Error).message, 'error')
    }
  }
}
