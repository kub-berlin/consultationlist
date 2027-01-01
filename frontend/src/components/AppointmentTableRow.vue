<script setup lang="ts">
import type { ConsultationAppointmentUI } from '@/types'
import { computed } from 'vue'

const { appointment, index } = defineProps<{
  appointment: ConsultationAppointmentUI
  index: number
}>()

const row = computed(() => {
  const { uiKey, ...rest } = appointment
  return rest
})
</script>
<template>
  <tr>
    <td>{{ index + 1 }}</td>
    <td v-for="(field, key) in row" :key="key">
      {{ field }}
    </td>
  </tr>
</template>
