import { afterEach, describe, expect, it } from 'vitest'
import { testAppointments } from '@/fixtures'
import { useConsultationAppointment } from '@/stores/consultationAppointment'
import { beforeEach } from 'vitest'
import { createPinia } from 'pinia'
import { copyObjects } from '@/utils/appointments'
import { enableAutoUnmount, mount, VueWrapper } from '@vue/test-utils'
import AppointmentTable from '@/components/AppointmentTable.vue'
import { nextTick } from 'vue'

let store: ReturnType<typeof useConsultationAppointment>
let pinia: ReturnType<typeof createPinia>
let wrapper: VueWrapper

enableAutoUnmount(afterEach)

beforeEach(() => {
  pinia = createPinia()
  store = useConsultationAppointment(pinia)
  wrapper = mount(AppointmentTable, { global: { plugins: [pinia] } })
})

describe('appointment schedule table', () => {
  it('shows sorted appointments', async () => {
    store.appointments = copyObjects(testAppointments)
    await nextTick()
    const data = wrapper
      .findAll('tbody tr')
      .map((row) => [
        row.find('td:nth-child(2)').text(),
        row.find('td:nth-child(3)').text(),
        row.find('td:nth-child(4)').text(),
      ])
    console.log(data)
    expect(data).toEqual([
      ['20.12.2026', '09:00', 'John'],
      ['20.12.2026', '09:45', 'John'],
      ['20.12.2026', '09:00', 'Lui'],
      ['20.12.2026', '09:45', 'Lui'],
      ['20.12.2026', '10:00', 'Lui'],
      ['21.12.2026', '09:00', 'John'],
      ['22.12.2026', '09:00', 'John'],
    ])
  })
})
