import { useNavigate, useSearchParams } from 'react-router-dom'
import { api } from '../api/client'
import { useApp } from '../AppContext'
import { CardRow } from '../components/CardRow'
import { PageTitle } from '../components/Layout'
import { ReservedNote } from '../components/ReservedNote'
import { Button, Chip, ErrorBox, Panel, Spinner } from '../components/ui'
import { useAsync } from '../hooks/useAsync'
import { useStarToggle } from '../hooks/useStarToggle'
import { emptySpec, specToSearch } from '../lib/session'
import { countBy, matchesStarFilter, starredItems } from '../lib/starred'

const split = (v: string | null) => (v ? v.split(',').filter(Boolean) : [])

/** The starred cards, filtered by theme and lecture (kept in the URL), and a review session of the selection. */
export default function Starred() {
  const { meta } = useApp()
  const navigate = useNavigate()
  const [sp, setSp] = useSearchParams()
  const { data, error, reload, setData } = useAsync(() => api.cards({ starred: true }), [])
  const toggleStar = useStarToggle(setData)

  const filter = { themes: split(sp.get('themes')), lectures: split(sp.get('lectures')) }
  const filtered = filter.themes.length + filter.lectures.length > 0
  const toggle = (key: 'themes' | 'lectures', id: string) => {
    const values = filter[key].includes(id) ? filter[key].filter((x) => x !== id) : [...filter[key], id]
    const next = new URLSearchParams(sp)
    if (values.length) next.set(key, values.join(','))
    else next.delete(key)
    setSp(next, { replace: true })
  }

  if (error) return <ErrorBox message={error} onRetry={reload} />
  if (!data || !meta) return <Spinner />

  // course order (the API lists own cards first, then official ones); the sort is stable
  const cards = data.cards
    .filter((c) => matchesStarFilter(c, filter))
    .sort((a, b) => a.lecture.localeCompare(b.lecture))
  const n = starredItems(cards)
  // each row counts within the other one's selection, so a chip's number is what tapping it gives
  const byTheme = countBy(data.cards.filter((c) => matchesStarFilter(c, { ...filter, themes: [] })), (c) => c.themes)
  const byLecture = countBy(data.cards.filter((c) => matchesStarFilter(c, { ...filter, lectures: [] })), (c) => [c.lecture])
  const themes = meta.themes.filter((t) => byTheme.has(t.id) || filter.themes.includes(t.id))
  const lectures = meta.lectures.filter((l) => byLecture.has(l.id) || filter.lectures.includes(l.id))

  return (
    <div>
      <PageTitle right={<span className="text-sm text-slate-500">{`${cards.length} of ${data.total} cards`}</span>}>
        Starred
      </PageTitle>
      <ReservedNote />
      <div className="mb-4 flex items-center gap-3">
        <Button
          variant="primary"
          disabled={!n}
          onClick={() => navigate(`/review?${specToSearch({ ...emptySpec('starred'), ...filter })}`)}
        >
          {filtered ? `Review these ${n}` : `Review all ${n}`}
        </Button>
        {filtered && (
          <button
            type="button"
            className="text-sm text-indigo-600 dark:text-indigo-400"
            onClick={() => setSp({}, { replace: true })}
          >
            Clear
          </button>
        )}
      </div>
      <div className="mb-2 flex gap-2 overflow-x-auto pb-1" role="group" aria-label="Lectures">
        {lectures.map((l) => (
          <Chip key={l.id} active={filter.lectures.includes(l.id)} onClick={() => toggle('lectures', l.id)} title={l.title}>
            <span className="whitespace-nowrap">
              {l.id} · {byLecture.get(l.id) ?? 0}
            </span>
          </Chip>
        ))}
      </div>
      <div className="mb-4 flex max-h-40 flex-wrap gap-2 overflow-y-auto sm:max-h-none" role="group" aria-label="Themes">
        {themes.map((t) => (
          <Chip key={t.id} active={filter.themes.includes(t.id)} onClick={() => toggle('themes', t.id)}>
            {t.label} · {byTheme.get(t.id) ?? 0}
          </Chip>
        ))}
      </div>
      <ul className="space-y-2">
        {cards.map((c) => (
          <CardRow key={c.id} c={c} onStar={() => toggleStar(c)} />
        ))}
      </ul>
      {!cards.length && (
        <Panel>
          <p className="text-slate-500">No starred card here. Tap ☆ on a card (or press M during a review) to bookmark it.</p>
        </Panel>
      )}
    </div>
  )
}
