<script lang="ts" setup>
import { useConsultationAppointment } from '@/stores/consultationAppointment'
const store = useConsultationAppointment()
import AppointmentRow from '@/components/AppointmentRow.vue'
import { appointmentFields } from '@/shared'
import { ref } from 'vue'
import AppointmentRowEdit from './AppointmentRowEdit.vue'
const isEditingRowKey = ref<string | null>(null)
</script>

<template>
  <h2>Rechtsberatungstermine</h2>
  <div v-if="store.isDemo === true">
    <p class="demo-banner">Demo data — saves are in memory</p>
    <button class="btn" @click="store.userIsEditor = !store.userIsEditor">
      {{ store.userIsEditor ? 'Viewer' : 'Editor' }}
    </button>
  </div>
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
          <th v-if="store.userIsEditor"></th>
          <th></th>
          <th scope="col" v-for="field in appointmentFields" :key="field">{{ field }}</th>
        </tr>
      </thead>
      <tbody>
        <template v-for="(appointment, index) in store.appointmentsUI" :key="appointment.uiKey">
          <AppointmentRowEdit
            v-if="store.userIsEditor && isEditingRowKey === appointment.uiKey"
            :appointment
            :index
            @is-editing-row-key="isEditingRowKey = $event"
          />
          <AppointmentRow
            v-else
            :appointment
            :index
            :disable="isEditingRowKey !== null"
            @is-editing-row-key="isEditingRowKey = $event"
          />
        </template>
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
  background-color: var(--color-surface);
}
.appointment-table td,
.appointment-table th {
  border: 1px solid var(--color-border);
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
  background-color: var(--color-warning);
  color: var(--color-warning-text);
  padding: 20px;
}
</style>
