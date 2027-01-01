import type {
  ConsultationAppointmentUI,
  ConsultationAppointment,
  ISODate,
  ISOTime,
  UIDate,
  UITime,
} from '@/types'

export const ISODateToUI = (date: ISODate) => {
  const [year, month, day] = date.split('-')
  return `${day}.${month}.${year}` as UIDate
}

export const ISOTimeToUI = (time: ISOTime) => {
  return time.slice(0, 5) as UITime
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

export const toAppointmentUI = (
  appointment: ConsultationAppointment,
): ConsultationAppointmentUI => {
  const { id: _id, ...appointmentUI } = {
    ...appointment,
    uiKey: `saved-${appointment.id}`,
    date: ISODateToUI(appointment.date),
    time: ISOTimeToUI(appointment.time),
  }
  return appointmentUI
}
