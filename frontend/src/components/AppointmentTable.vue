<script lang="ts" setup>
import { useConsultationAppointment } from '@/stores/consultationAppointment'
const store = useConsultationAppointment()
import AppointmentTableRow from '@/components/AppointmentTableRow.vue'
import { appointmentFields } from '@/shared'
</script>

<template>
  <h2>Rechtsberatungstermine</h2>
  <p v-if="store.isDemo === true" class="demo-banner">Demo data — saves are in memory</p>
  <div
    v-if="store.appointmentsUI.length > 0"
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
        <AppointmentTableRow
          v-for="(appointment, index) in store.appointmentsUI"
          :key="appointment.uiKey"
          :appointment
          :index
        />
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
.demo-banner {
  background-color: var(--color-warning-bg);
  color: var(--color-warning-text);
  padding: 20px;
}
</style>
