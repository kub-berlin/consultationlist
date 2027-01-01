import type { ConsultationAppointment } from '@/types'

export const appointmentFields = {
  date: 'Datum',
  time: 'Uhrzeit',
  consultant: 'Berater*in',
  advice_seeker: 'Ratsuchende*r',
  language: 'Sprache',
  first_time: 'Erstes Mal',
  concern: 'Anliegen',
  comment: 'Kommentar',
} satisfies Record<Exclude<keyof ConsultationAppointment, 'id'>, string>
