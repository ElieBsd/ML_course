import { Link } from 'react-router-dom'
import type { CardSummary } from '../api/types'
import { previewText } from '../lib/text'
import { OriginBadge, Tag } from './ui'

const STATE_STYLE: Record<string, string> = {
  new: 'bg-sky-500',
  learning: 'bg-orange-500',
  relearning: 'bg-orange-500',
  review: 'bg-emerald-500',
}

/** One card of a list (Browse, Starred), with its star button. */
export function CardRow({ c, onStar }: { c: CardSummary; onStar: () => void }) {
  const on = c.items.some((i) => i.starred)
  return (
    <li className="relative">
      <Link
        to={`/browse/${c.id}`}
        className={`block rounded-2xl bg-white p-3.5 pr-14 shadow-sm ring-1 ring-slate-200 hover:ring-indigo-400 dark:bg-slate-900 dark:ring-slate-800 ${
          c.active ? '' : 'opacity-60'
        }`}
      >
        <div className="mb-1.5 flex flex-wrap items-center gap-1.5">
          <OriginBadge origin={c.origin} examLabel={c.exam_label} />
          <Tag>{c.lecture}</Tag>
          <Tag>{c.type}</Tag>
          {!c.active && <Tag>inactive</Tag>}
          <span className="ml-auto flex items-center gap-1" aria-label="Item states">
            {c.items.map((i) => (
              <span
                key={i.item_id}
                title={`${i.item_id}: ${i.suspended ? 'suspended' : i.state}`}
                className={`h-2.5 w-2.5 rounded-full ${i.suspended ? 'bg-slate-300 dark:bg-slate-600' : STATE_STYLE[i.state]}`}
              />
            ))}
          </span>
        </div>
        <p className="text-[0.95rem] text-slate-700 dark:text-slate-200">{previewText(c.front)}</p>
        <p className="mt-1 font-mono text-xs text-slate-400">{c.id}</p>
      </Link>
      <button
        type="button"
        onClick={onStar}
        aria-pressed={on}
        aria-label={on ? `Remove star from ${c.id}` : `Star ${c.id}`}
        title={on ? 'Starred — tap to remove' : 'Star: bookmark this card'}
        className={`absolute right-1.5 bottom-1.5 flex h-11 w-11 items-center justify-center rounded-xl text-xl hover:bg-slate-100 dark:hover:bg-slate-800 ${
          on ? 'text-amber-500 dark:text-amber-400' : 'text-slate-400 dark:text-slate-500'
        }`}
      >
        <span aria-hidden="true">{on ? '★' : '☆'}</span>
      </button>
    </li>
  )
}
