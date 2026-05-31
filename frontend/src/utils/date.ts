import dayjs from 'dayjs'

export const formatDate = (date?: string | null, format: string = 'YYYY-MM-DD') => {
  if (!date) return '-'
  return dayjs(date).format(format)
}

export const formatDateTime = (date?: string | null, format: string = 'YYYY-MM-DD HH:mm') => {
  if (!date) return '-'
  return dayjs(date).format(format)
}

export const formatDuration = (days: number) => {
  if (days < 1) return `${Math.round(days * 24)}小时`
  if (days < 30) return `${days}天`
  return `${Math.round(days / 30)}月`
}

export const formatPercentage = (value: number, decimals: number = 2) => {
  return `${(value * 100).toFixed(decimals)}%`
}

export const formatNumber = (value: number) => {
  return value.toLocaleString('zh-CN')
}

export const calculateDaysBetween = (start?: string | null, end?: string | null) => {
  if (!start || !end) return 0
  return dayjs(end).diff(dayjs(start), 'day')
}
