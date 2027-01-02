<script setup lang="ts">
import type { ConsultationAppointmentUI } from '@/types'
import { computed } from 'vue'
import { useConsultationAppointment } from '@/stores/consultationAppointment'
const store = useConsultationAppointment()

const { appointment, index } = defineProps<{
  appointment: ConsultationAppointmentUI
  index: number
  disable?: boolean
}>()

const row = computed(() => {
  const { uiKey, ...rest } = appointment
  return rest
})

const emit = defineEmits<{ isEditingRowKey: [key: string] }>()
</script>
<template>
  <tr>
    <td v-if="store.userIsEditor">
      <button
        :disabled="disable"
        class="btn"
        :class="disable ? 'btn--disabled-edit' : 'btn--edit'"
        @click="emit('isEditingRowKey', appointment.uiKey)"
      >
        edit
      </button>
    </td>
    <td>{{ index + 1 }}</td>
    <td v-for="(field, key) in row" :key="key">
      {{ field }}
    </td>
  </tr>
</template>
<style lang="css" scoped>
.actions button {
  display: block;
}
</style>
