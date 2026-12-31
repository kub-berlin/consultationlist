<script lang="ts" setup>
import type { ConsultationAppointment } from '@/types'
import { dateConverter, timeConverter } from '@/utils'

const appointments: ConsultationAppointment[] = [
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
const appointmentFields = {
  date: 'Datum',
  time: 'Uhrzeit',
  advice_seeker: 'Ratsuchende*r',
  consultant: 'Berater*in',
  language: 'Sprache',
  first_time: 'Erstes Mal',
  concern: 'Anliegen',
  comment: 'Kommentar',
} satisfies Record<Exclude<keyof ConsultationAppointment, 'id'>, string>
</script>

<template>
  <h2>Rechtsberatungstermine</h2>
  <div
    v-if="appointments.length > 0"
    class="table-scroll"
    tabindex="0"
    role="region"
    aria-label="Consultation schedule"
  >
    <table class="appointment-table">
      <thead>
        <tr>
          <th scope="col"></th>
          <th scope="col" v-for="field in appointmentFields" :key="field">{{ field }}</th>
        </tr>
      </thead>
      <tbody>
        <tr v-for="(appointment, index) in appointments" :key="appointment.id">
          <td>{{ index + 1 }}</td>
          <td v-for="(_, key) in appointmentFields" :key="key">
            {{
              key === 'date'
                ? dateConverter(appointment[key])
                : key === 'time'
                  ? timeConverter(appointment[key])
                  : appointment[key]
            }}
          </td>
        </tr>
      </tbody>
    </table>
  </div>
  <p v-else>Keine Termine</p>
</template>

<style lang="css">
.table-scroll {
  overflow-x: auto;
}
.appointment-table {
  width: 70rem;
  border-collapse: collapse;
}
.appointment-table td,
.appointment-table th {
  border: 1px solid;
  padding: 2px 0.5rem;
  text-align: start;
  vertical-align: top;
  max-width: 15rem;
}
.appointment-table thead {
  background-color: var(--color-header);
}
.appointment-table tbody tr:nth-child(even) {
  background-color: var(--color-row-alt);
}
</style>
