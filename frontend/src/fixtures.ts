import type { ConsultationAppointment } from './types'

export const testAppointments: ConsultationAppointment[] = [
  {
    id: 3,
    date: '2026-12-20',
    time: '09:45:00',
    advice_seeker: 'Jack',
    consultant: 'John',
    language: 'Chinese',
    first_time: true,
    concern: null,
    comment: null,
  },
  {
    id: 7,
    date: '2026-12-20',
    time: '10:00:00',
    advice_seeker: 'Joe',
    consultant: 'John',
    language: 'Japanese',
    first_time: false,
    concern: 'Asylum',
    comment: '0187989898',
  },
  {
    id: 1,
    date: '2026-12-21',
    time: '09:00:00',
    advice_seeker: 'Joe',
    consultant: 'John',
    language: 'Japanese',
    first_time: false,
    concern:
      'Asylum seeker needs to get an appointment by a lawyer to see if the BAMF interview transcription did cover every important fact of her case',
    comment: '0187989898',
  },
]
