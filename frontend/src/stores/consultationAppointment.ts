import { ref } from 'vue'
import { defineStore } from 'pinia'
import type { ConsultationAppointment } from '@/types'
import { testAppointments } from '@/fixtures'

export const useConsultationAppointment = defineStore('consultationAppointment', () => {
  const appointments = ref<ConsultationAppointment[]>(
    testAppointments.map((appointment) => ({ ...appointment })),
  )
  return { appointments }
})
