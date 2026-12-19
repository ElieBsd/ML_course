import { useCallback, useEffect, useState } from 'react'
import { api } from '../api/client'
import type { VersionInfo } from '../api/types'
import { versionStatus } from '../lib/version'

/** Server version vs this bundle; re-checked whenever the app comes back to the foreground (PWA resume on iPhone). */
export function useVersion() {
  const [info, setInfo] = useState<VersionInfo | null>(null)
  const [error, setError] = useState<string | null>(null)
  const check = useCallback(() => {
    api
      .version()
      .then((v) => {
        setInfo(v)
        setError(null)
      })
      .catch((e: Error) => setError(e.message))
  }, [])
  useEffect(() => {
    check()
    const onVisible = () => {
      if (document.visibilityState === 'visible') check()
    }
    document.addEventListener('visibilitychange', onVisible)
    return () => document.removeEventListener('visibilitychange', onVisible)
  }, [check])
  return { info, error, status: versionStatus(info, error), check }
}
