export type ISODate = `${number}-${number}-${number}`

export type ISOTime = `${number}:${number}:${number}`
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
