import { useState } from 'react'
import { useVersion } from '../hooks/useVersion'
import { shortDate, UI_BUILD, updateNow } from '../lib/version'
import { Button } from './ui'

const PILL = 'inline-flex items-center gap-1.5 rounded-full px-2.5 py-0.5 text-xs font-medium'

/** One-line status under the Home title: is this device running the build the server serves? */
export function VersionLine() {
  const { info, status } = useVersion()
  const server = info?.server
  const where = server ? `server ${server.commit} · ${shortDate(server.date)}` : null
  switch (status) {
    case 'ok':
      return (
        <p className="-mt-2 flex flex-wrap items-center gap-2 text-xs text-slate-500 dark:text-slate-400">
          <span className={`${PILL} bg-emerald-100 text-emerald-800 dark:bg-emerald-500/15 dark:text-emerald-300`}>
            ✓ Up to date
          </span>
          {where}
        </p>
      )
    case 'stale':
      return null // the Layout banner says it, with the button
    case 'offline':
      return (
        <p className="-mt-2 text-xs">
          <span className={`${PILL} bg-slate-200 text-slate-700 dark:bg-slate-800 dark:text-slate-300`}>
            ○ Server unreachable: version not checked
          </span>
        </p>
      )
    case 'dev':
      return (
        <p className="-mt-2 text-xs">
          <span className={`${PILL} bg-slate-200 text-slate-700 dark:bg-slate-800 dark:text-slate-300`}>
            Dev build {where && `· ${where}`}
          </span>
        </p>
      )
    default:
      return null
  }
}

/** Shown on every page when the server serves a newer UI build than the one cached on this device. */
export function StaleBanner() {
  const { info, status } = useVersion()
  const [busy, setBusy] = useState(false)
  if (status !== 'stale') return null
  return (
    <div
      className="flex flex-wrap items-center justify-center gap-x-3 gap-y-1 bg-amber-500 px-4 py-2 text-center text-sm font-medium text-amber-950"
      role="alert"
    >
      <span>
        A newer version is on the server{info?.ui ? ` (${info.ui.commit})` : ''}; this device runs {UI_BUILD.commit}.
      </span>
      <button
        type="button"
        disabled={busy}
        className="rounded-lg bg-amber-950 px-3 py-1 text-amber-50 disabled:opacity-60"
        onClick={() => {
          setBusy(true)
          void updateNow()
        }}
      >
        {busy ? 'Updating…' : 'Update now'}
      </button>
    </div>
  )
}

/** Details for Settings. */
export function VersionDetails() {
  const { info, status, check } = useVersion()
  const [busy, setBusy] = useState(false)
  const label: Record<typeof status, string> = {
    ok: '✓ Up to date: this device runs the build the server serves.',
    stale: '⚠ Out of date: the server serves a newer build than this device.',
    offline: '○ Server unreachable: could not compare.',
    dev: 'Dev build (vite dev server): always current.',
    unknown: 'The server has no build info (frontend not built there).',
    checking: 'Checking…',
  }
  const row = (k: string, v: string, mono = true) => (
    <div className="flex justify-between gap-4 py-1">
      <span className="shrink-0 text-slate-500 dark:text-slate-400">{k}</span>
      <span className={`text-right ${mono ? 'font-mono text-[0.8rem]' : ''}`}>{v}</span>
    </div>
  )
  return (
    <div className="space-y-3 text-sm">
      <p className={status === 'ok' ? 'text-emerald-700 dark:text-emerald-300' : status === 'stale' ? 'text-amber-700 dark:text-amber-300' : ''}>
        {label[status]}
      </p>
      <div className="divide-y divide-slate-100 dark:divide-slate-800">
        {row('Server code + cards', info?.server ? `${info.server.commit} · ${shortDate(info.server.date)}` : '—')}
        {row('Server commit message', info?.server?.subject ?? '—', false)}
        {row('UI served by the server', info?.ui ? `${info.ui.commit} · built ${shortDate(info.ui.built_at)}` : '—')}
        {row('UI on this device', UI_BUILD.id === 'dev' ? 'dev' : `${UI_BUILD.commit} · built ${shortDate(UI_BUILD.built_at)}`)}
        {row('Cards visible (reserved finals hidden)', info ? String(info.cards) : '—')}
      </div>
      <div className="flex gap-2">
        <Button onClick={check}>Check again</Button>
        <Button
          variant={status === 'stale' ? 'primary' : 'secondary'}
          disabled={busy}
          onClick={() => {
            setBusy(true)
            void updateNow()
          }}
        >
          {busy ? 'Reloading…' : 'Force update + reload'}
        </Button>
      </div>
    </div>
  )
}
