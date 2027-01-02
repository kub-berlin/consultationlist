<script setup lang="ts">
import type { ConsultationAppointmentUI } from '@/types'
import { computed } from 'vue'

const { appointment, index } = defineProps<{
  appointment: ConsultationAppointmentUI
  index: number
}>()

const emit = defineEmits<{ isEditingRowKey: [key: null] }>()

const row = computed(() => {
  const { uiKey, ...rest } = appointment
  return rest
})
</script>
<template>
  <tr>
    <td>
      <div class="actions">
        <button class="btn btn--save">save</button>
        <button class="btn btn--cancel" @click="emit('isEditingRowKey', null)">cancel</button>
      </div>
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
