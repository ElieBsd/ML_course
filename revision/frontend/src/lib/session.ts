import type { Mode } from '../api/types'

export function newSessionId(): string {
  if (typeof crypto !== 'undefined' && 'randomUUID' in crypto) return crypto.randomUUID()
  return `s-${Date.now().toString(36)}-${Math.random().toString(36).slice(2, 10)}`
}

/** What a review session is asked to do. Serialized in the /review URL so sessions are linkable. */
export interface StudySpec {
  mode: Mode
  weeks: number[]
  lectures: string[]
  themes: string[]
  origins: string[]
  /** Origins allowed for new cards only (due cards are not filtered); empty = all. */
  newOrigins: string[]
  types: string[]
  core: boolean
  includeNotDue: boolean
  /** Drills: never-seen cards first, then seen ones up to `limit`. */
  unseenFirst: boolean
  limit?: number
}

export const emptySpec = (mode: Mode = 'study'): StudySpec => ({
  mode,
  weeks: [],
  lectures: [],
  themes: [],
  origins: [],
  newOrigins: [],
  types: [],
  core: false,
  includeNotDue: false,
  unseenFirst: false,
})

/** Home "Study · official": every due card, but new cards only from official exams. */
export const officialSpec = (): StudySpec => ({ ...emptySpec(), newOrigins: ['exam_official'] })

/** Exam series: `limit` official questions of the selection, never-seen ones first. */
export const examSeriesSpec = (selection: StudySpec, limit: number): StudySpec => ({
  ...selection,
  mode: 'exam',
  origins: ['exam_official'],
  includeNotDue: true,
  unseenFirst: true,
  limit,
})

const list = (v: string | null) => (v ? v.split(',').filter(Boolean) : [])

export function specFromSearch(sp: URLSearchParams): StudySpec {
  const mode = (sp.get('mode') as Mode) || 'study'
  const limit = sp.get('limit')
  return {
    mode: ['study', 'exam', 'weak', 'drill', 'starred'].includes(mode) ? mode : 'study',
    weeks: list(sp.get('weeks')).map(Number).filter((n) => Number.isFinite(n)),
    lectures: list(sp.get('lectures')),
    themes: list(sp.get('themes')),
    origins: list(sp.get('origins')),
    newOrigins: list(sp.get('new_origins')),
    types: list(sp.get('types')),
    core: sp.get('core') === 'true',
    includeNotDue: sp.get('include_not_due') === 'true',
    unseenFirst: sp.get('unseen_first') === 'true',
    limit: limit ? Number(limit) : undefined,
  }
}

/** Query params shared by the /review URL and GET /api/queue. */
export function specToParams(s: StudySpec): Record<string, string | number | boolean | undefined> {
  return {
    mode: s.mode,
    weeks: s.weeks.join(',') || undefined,
    lectures: s.lectures.join(',') || undefined,
    themes: s.themes.join(',') || undefined,
    origins: s.origins.join(',') || undefined,
    new_origins: s.newOrigins.join(',') || undefined,
    types: s.types.join(',') || undefined,
    core: s.core || undefined,
    include_not_due: s.includeNotDue || undefined,
    unseen_first: s.unseenFirst || undefined,
    limit: s.limit,
  }
}

export function specToSearch(s: StudySpec): string {
  const u = new URLSearchParams()
  for (const [k, v] of Object.entries(specToParams(s))) if (v !== undefined) u.set(k, String(v))
  return u.toString()
}

export function describeSpec(s: StudySpec): string {
  const official = s.newOrigins.join() === 'exam_official' // short: the title is cut early on a phone
  const base =
    s.mode === 'exam'
      ? s.includeNotDue
        ? s.unseenFirst
          ? 'Exam series'
          : 'Exam drill (all unlocked)'
        : 'Exam mode'
      : s.mode === 'weak'
        ? 'Weak points'
        : s.mode === 'drill'
          ? `Custom drill${s.limit ? ` · ${s.limit}` : ''}`
          : s.mode === 'starred'
            ? 'Starred'
            : official
              ? 'Official'
              : 'Study'
  const parts: string[] = []
  if (s.weeks.length) parts.push(`week ${s.weeks.join(', ')}`)
  if (s.lectures.length) parts.push(s.lectures.join(', '))
  if (s.themes.length) parts.push(s.themes.join(', '))
  if (s.origins.length && !s.unseenFirst) parts.push(s.origins.map(originShort).join(', '))
  if (s.newOrigins.length && !official) parts.push(`new: ${s.newOrigins.map(originShort).join(', ')}`)
  if (s.types.length) parts.push(s.types.join(', '))
  if (s.core) parts.push('essentials')
  return parts.length ? `${base} — ${parts.join(' · ')}` : base
}

export function originShort(o: string): string {
  return o === 'exam_official' ? 'official exam' : o === 'exam_style' ? 'unofficial exam-style' : 'concept'
}
