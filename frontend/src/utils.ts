import type { ISODate, ISOTime } from './types'

export const dateConverter = (date: ISODate) => {
  const [year, month, day] = date.split('-')
  return `${day}.${month}.${year}`
}

export const timeConverter = (time: ISOTime) => {
  return time.slice(0, 5)
}
