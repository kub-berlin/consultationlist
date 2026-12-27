from consultations.tests.factories import ConsultationAppointmentFactory


def create_batch_appointments(number: int):
    for _ in range(number):
        ConsultationAppointmentFactory()
