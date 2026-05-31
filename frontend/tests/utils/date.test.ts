import { describe, it, expect } from 'vitest'
import { formatDate, formatPercentage, formatNumber } from '../../src/utils/date'

describe('Date Utils', () => {
  it('formatDate returns - for null date', () => {
    expect(formatDate(null)).toBe('-')
    expect(formatDate(undefined)).toBe('-')
  })

  it('formatDate formats date correctly', () => {
    const date = '2024-01-15T10:30:00'
    expect(formatDate(date)).toBe('2024-01-15')
  })

  it('formatDate respects custom format', () => {
    const date = '2024-01-15T10:30:00'
    expect(formatDate(date, 'YYYY/MM/DD')).toBe('2024/01/15')
  })
})

describe('Number Utils', () => {
  it('formatPercentage converts decimal to percentage', () => {
    expect(formatPercentage(0.5)).toBe('50.00%')
    expect(formatPercentage(0.1234, 1)).toBe('12.3%')
  })

  it('formatNumber adds thousand separators', () => {
    expect(formatNumber(1234)).toBe('1,234')
    expect(formatNumber(1234567)).toBe('1,234,567')
  })
})
