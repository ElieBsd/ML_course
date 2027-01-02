import { useEffect, useState } from 'react'
import { Link, useSearchParams } from 'react-router-dom'
import { api } from '../api/client'
import { useApp } from '../AppContext'
import { CardRow } from '../components/CardRow'
import { ReservedNote } from '../components/ReservedNote'
import { PageTitle } from '../components/Layout'
import { Chip, ErrorBox, Panel, Spinner } from '../components/ui'
import { useAsync } from '../hooks/useAsync'
import { useStarToggle } from '../hooks/useStarToggle'

export default function Browse() {
  const { meta } = useApp()
  const [sp, setSp] = useSearchParams()
  const [q, setQ] = useState(sp.get('q') ?? '')
  const lecture = sp.get('lecture') ?? ''
  const origin = sp.get('origin') ?? ''
  const type = sp.get('type') ?? ''
  const starred = sp.get('starred') === '1'

  useEffect(() => {
    const t = setTimeout(() => {
      const next = new URLSearchParams(sp)
      if (q) next.set('q', q)
      else next.delete('q')
      if (next.toString() !== sp.toString()) setSp(next, { replace: true })
    }, 250)
    return () => clearTimeout(t)
  }, [q]) // eslint-disable-line react-hooks/exhaustive-deps

  const query = sp.get('q') ?? ''
  const { data, error, loading, reload, setData } = useAsync(
    () =>
      api.cards({
        q: query || undefined,
        lectures: lecture || undefined,
        origins: origin || undefined,
        types: type || undefined,
        starred: starred || undefined,
      }),
    [query, lecture, origin, type, starred],
  )

  const toggleStar = useStarToggle(setData)

  const setParam = (k: string, v: string) => {
    const next = new URLSearchParams(sp)
    if (next.get(k) === v || !v) next.delete(k)
    else next.set(k, v)
    setSp(next, { replace: true })
  }

  return (
    <div>
      <PageTitle
        right={
          <span className="flex items-center gap-3 text-sm text-slate-500">
            {data && `${data.total} cards`}
            <Link to={`/sheet${lecture ? `?lecture=${lecture}` : ''}`} className="text-indigo-600 hover:underline dark:text-indigo-400">
              Sheet view →
            </Link>
          </span>
        }
      >
        Browse
      </PageTitle>
      <ReservedNote />
      <input
        type="search"
        value={q}
        onChange={(e) => setQ(e.target.value)}
        placeholder="Search fronts, answers, explanations, ids…"
        aria-label="Search cards"
        className="mb-3 h-12 w-full rounded-xl border border-slate-200 bg-white px-4 text-base dark:border-slate-700 dark:bg-slate-900"
      />
      <div className="mb-2 flex gap-2 overflow-x-auto pb-1">
        {meta?.lectures.map((l) => (
          <Chip key={l.id} active={lecture === l.id} onClick={() => setParam('lecture', l.id)} title={l.title}>
            {l.id}
          </Chip>
        ))}
      </div>
      <div className="mb-4 flex flex-wrap gap-2">
        <Chip active={starred} onClick={() => setParam('starred', '1')}>
          <span className={starred ? '' : 'text-amber-500 dark:text-amber-400'} aria-hidden="true">
            ★
          </span>{' '}
          Starred
        </Chip>
        {(
          [
            ['origin', 'concept', 'Concept'],
            ['origin', 'exam_official', 'Official exam'],
            ['origin', 'exam_style', 'Unofficial'],
            ['type', 'basic', 'Q→A'],
            ['type', 'cloze', 'Cloze'],
            ['type', 'tf', 'T/F'],
            ['type', 'mcq', 'MCQ'],
          ] as const
        ).map(([k, v, l]) => (
          <Chip key={v} active={(k === 'origin' ? origin : type) === v} onClick={() => setParam(k, v)}>
            {l}
          </Chip>
        ))}
      </div>
      {error && <ErrorBox message={error} onRetry={reload} />}
      {loading && !data && <Spinner />}
      {data && (
        <ul className={`space-y-2 ${loading ? 'opacity-60' : ''}`}>
          {data.cards.map((c) => (
            <CardRow key={c.id} c={c} onStar={() => toggleStar(c)} />
          ))}
          {!data.cards.length && (
            <Panel>
              <p className="text-slate-500">
                {starred ? 'No starred card matches. Tap ☆ on a card (here or during a review) to bookmark it.' : 'No card matches.'}
              </p>
            </Panel>
          )}
        </ul>
      )}
    </div>
  )
}
