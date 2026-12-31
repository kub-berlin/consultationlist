import type { ConsultationAppointment, ISODate, ISOTime } from './types'

export const ISODateToGerman = (date: ISODate) => {
  const [year, month, day] = date.split('-')
  return `${day}.${month}.${year}`
}

export const timeConverter = (time: ISOTime) => {
  return time.slice(0, 5)
}
export const copyObjects = <T>(listOfObjects: T[]): T[] => {
  return listOfObjects.map((obj) => ({ ...obj }))
}

export const sortConsultationAppointments = (appointments: ConsultationAppointment[]) =>
  [...appointments].sort(
    (a, b) =>
      a.date.localeCompare(b.date) ||
      a.consultant.localeCompare(b.consultant, 'de') ||
      a.time.localeCompare(b.time) ||
      a.id - b.id,
  )
