import { describe, expect, it } from 'vitest'
import { reservedNote, toggleReserved } from '../reserve'

describe('toggleReserved', () => {
  it('lifts one year and keeps the others', () => {
    expect(toggleReserved([2024, 2025], 2024, false)).toEqual([2025])
    expect(toggleReserved([2025], 2025, false)).toEqual([])
  })
  it('adds a year once, sorted', () => {
    expect(toggleReserved([2025], 2024, true)).toEqual([2024, 2025])
    expect(toggleReserved([2024, 2025], 2025, true)).toEqual([2024, 2025])
  })
})

describe('reservedNote', () => {
  it('is null when nothing is reserved', () => {
    expect(reservedNote([])).toBeNull()
    expect(reservedNote(undefined)).toBeNull()
  })
  it('names the hidden finals', () => {
    expect(reservedNote([2025])).toBe('Final 2025 hidden (kept for mock exams).')
    expect(reservedNote([2024, 2025])).toBe('Finals 2024 and 2025 hidden (kept for mock exams).')
  })
})
