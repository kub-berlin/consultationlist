import { describe, expect, it } from 'vitest'
import { dateConverter, timeConverter } from '@/utils.ts'

describe('dateConverter', () => {
  it('convert iso date to german format for UI', () => {
    expect(dateConverter('2026-12-21')).toBe('21.12.2026')
  })
})

describe('timeConverter', () => {
  it('convert iso time HH:MM', () => {
    expect(timeConverter('09:45:00')).toBe('09:45')
  })
})
