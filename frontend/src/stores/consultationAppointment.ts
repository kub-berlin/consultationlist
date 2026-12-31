import { ref } from 'vue'
import { defineStore } from 'pinia'
import type { ConsultationAppointment } from '@/types'
import { testAppointments } from '@/fixtures'
const isDemo = ref<boolean>(import.meta.env.DEV && import.meta.env.VITE_DEMO_MODE === 'true')

export const useConsultationAppointment = defineStore('consultationAppointment', () => {
  const appointments = ref<ConsultationAppointment[]>(
    isDemo.value ? testAppointments.map((appointment) => ({ ...appointment })) : [],
  )
  return { appointments, isDemo }
})
