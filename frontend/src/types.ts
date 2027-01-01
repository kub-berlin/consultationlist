export type ISODate = `${number}-${number}-${number}`

export type ISOTime = `${number}:${number}:${number}`

export type UIDate = `${number}.${number}.${number}`

export type UITime = `${number}:${number}`

export type ConsultationAppointment = {
  id: number
  date: ISODate
  time: ISOTime
  advice_seeker: string
  consultant: string
  language: string
  first_time: boolean
  concern: string | null
  comment: string | null
}

export type ConsultationAppointmentUI = Omit<ConsultationAppointment, 'id' | 'date' | 'time'> & {
  uiKey: string
  date: UIDate
  time: UITime
}
