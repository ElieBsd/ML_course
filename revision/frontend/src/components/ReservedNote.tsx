import { Link } from 'react-router-dom'
import { useApp } from '../AppContext'
import { reservedNote } from '../lib/reserve'

/** One-line reminder that reserved finals are hidden from this view, with a link to lift them. */
export function ReservedNote() {
  const { settings } = useApp()
  const note = reservedNote(settings?.reserved_exams)
  if (!note) return null
  return (
    <p className="mb-3 text-sm text-slate-500 dark:text-slate-400" data-testid="reserved-note">
      🔒 {note}{' '}
      <Link to="/settings" className="text-indigo-600 hover:underline dark:text-indigo-400">
        Settings
      </Link>
    </p>
  )
}
