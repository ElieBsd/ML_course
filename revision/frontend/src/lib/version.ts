import type { UiBuild, VersionInfo } from '../api/types'

declare const __UI_BUILD__: UiBuild

/** The UI build this bundle was made from (set by vite.config.ts; id 'dev' under the dev server). */
export const UI_BUILD: UiBuild = __UI_BUILD__

export type VersionStatus = 'checking' | 'ok' | 'stale' | 'offline' | 'dev' | 'unknown'

export function versionStatus(info: VersionInfo | null, error: string | null): VersionStatus {
  if (UI_BUILD.id === 'dev') return 'dev'
  if (error) return 'offline'
  if (!info) return 'checking'
  if (!info.ui) return 'unknown'
  return info.ui.id === UI_BUILD.id ? 'ok' : 'stale'
}

/** Fetch the new app shell and reload. The service worker uses skipWaiting + clientsClaim, so once a new worker is
 * installed it takes control at once; reload then serves the new bundle. Without a pending worker, reload directly. */
export async function updateNow(): Promise<void> {
  const sw = 'serviceWorker' in navigator ? navigator.serviceWorker : null
  const reg = sw ? await sw.getRegistration() : undefined
  if (sw && reg) {
    try {
      await reg.update()
    } catch {
      /* offline: the reload below will tell */
    }
    if (reg.installing || reg.waiting) {
      await new Promise<void>((resolve) => {
        sw.addEventListener('controllerchange', () => resolve(), { once: true })
        setTimeout(resolve, 15000)
      })
    }
  }
  window.location.reload()
}

export function shortDate(iso: string): string {
  const d = new Date(iso)
  if (Number.isNaN(d.getTime())) return iso
  return d.toLocaleString('en-GB', { day: 'numeric', month: 'short', hour: '2-digit', minute: '2-digit' })
}
