import { computed, ref } from 'vue'
import { defineStore } from 'pinia'
import type { ConsultationAppointment } from '@/types'
import { testAppointments } from '@/fixtures'
import { copyObjects, sortConsultationAppointments, toAppointmentUI } from '@/utils/appointments'
const isDemo = ref<boolean>(import.meta.env.DEV && import.meta.env.VITE_DEMO_MODE === 'true')

export const useConsultationAppointment = defineStore('consultationAppointment', () => {
  const appointments = ref<ConsultationAppointment[]>(
    isDemo.value ? testAppointments.map((appointment) => ({ ...appointment })) : [],
  )

  const appointmentsUI = computed(() => {
    return sortConsultationAppointments(copyObjects(appointments.value)).map(toAppointmentUI)
  })
  return { appointments, appointmentsUI, isDemo }
})
