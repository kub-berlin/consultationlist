<script setup lang="ts">
import { appointmentFields } from '@/shared'
import type { ConsultationAppointment } from '@/types'
import { ISODateToGerman, timeConverter } from '@/utils'

const { appointment, index } = defineProps<{
  appointment: ConsultationAppointment
  index: number
}>()
</script>
<template>
  <tr>
    <td>{{ index + 1 }}</td>
    <td v-for="(_, key) in appointmentFields" :key="key">
      {{
        key === 'date'
          ? ISODateToGerman(appointment[key])
          : key === 'time'
            ? timeConverter(appointment[key])
            : appointment[key]
      }}
    </td>
  </tr>
</template>
