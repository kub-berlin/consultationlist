import { beforeEach, describe, expect, it } from 'vitest'
import {
  ISODateToUI,
  ISOTimeToUI,
  copyObjects,
  sortConsultationAppointments,
  toAppointmentUI,
} from '@/utils/appointments'
import { testAppointments } from '@/fixtures'
import type { ConsultationAppointment } from '@/types'

describe('ISODateToGerman', () => {
  it('convert ISO date to german format for UI', () => {
    expect(ISODateToUI('2026-12-21')).toBe('21.12.2026')
  })
})

describe('timeConverter', () => {
  it('convert ISO time to HH:MM', () => {
    expect(ISOTimeToUI('09:45:00')).toBe('09:45')
  })
})

describe('sortConsultationAppointments', () => {
  let appointments: ConsultationAppointment[] = []
  beforeEach(() => {
    appointments = copyObjects(testAppointments.slice(0, 3))
  })
  it('orders by date', () => {
    const data = ['2023-01-01', '2022-11-09', '2022-12-31'] as const
    appointments = appointments.map((appointment, index) => ({
      ...appointment,
      date: data[index]!,
    }))
    const sorted = sortConsultationAppointments(appointments)
    expect(sorted.map((appointment) => appointment.date)).toEqual([
      '2022-11-09',
      '2022-12-31',
      '2023-01-01',
    ])
  })
  it('orders by consultant when date match', () => {
    const data = [
      ['2022-12-01', 'Clara'],
      ['2022-11-09', 'Alfons'],
      ['2022-12-01', 'Alfons'],
    ] as const
    appointments = appointments.map((appointment, index) => ({
      ...appointment,
      date: data[index]![0]!,
      consultant: data[index]![1]!,
    }))
    const sorted = sortConsultationAppointments(appointments)
    expect(sorted.map((appointment) => [appointment.date, appointment.consultant])).toEqual([
      ['2022-11-09', 'Alfons'],
      ['2022-12-01', 'Alfons'],
      ['2022-12-01', 'Clara'],
    ])
  })
  it('orders by time when date and consultant match', () => {
    const data = [
      ['2022-12-01', 'Clara', '10:00:00'],
      ['2022-11-09', 'Alfons', '10:00:00'],
      ['2022-12-01', 'Clara', '09:00:00'],
    ] as const
    appointments = appointments.map((appointment, index) => ({
      ...appointment,
      date: data[index]![0]!,
      consultant: data[index]![1]!,
      time: data[index]![2],
    }))
    const sorted = sortConsultationAppointments(appointments)
    expect(
      sorted.map((appointment) => [appointment.date, appointment.consultant, appointment.time]),
    ).toEqual([
      ['2022-11-09', 'Alfons', '10:00:00'],
      ['2022-12-01', 'Clara', '09:00:00'],
      ['2022-12-01', 'Clara', '10:00:00'],
    ])
  })
})

describe('appointmentToUI', () => {
  let appointment: ConsultationAppointment
  beforeEach(() => {
    appointment = copyObjects(testAppointments.slice(0, 1))[0]!
  })
  it('converts date', () => {
    appointment.date = '2025-12-01'
    expect(toAppointmentUI(appointment).date).toEqual('01.12.2025')
  })
  it('converts time', () => {
    appointment.time = '10:45:00'
    expect(toAppointmentUI(appointment).time).toEqual('10:45')
  })
})
