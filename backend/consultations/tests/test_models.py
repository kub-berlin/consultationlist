import pytest

from consultations.models import ConsultationAppointment
from consultations.tests.utils import create_batch_appointments


@pytest.mark.django_db
def test_use_position_field_for_ordering():
    create_batch_appointments(3)
    assert list(ConsultationAppointment.objects.values_list("position", flat=True)) == [
        1,
        2,
        3,
    ]
    create_batch_appointments(4)

    assert list(ConsultationAppointment.objects.values_list("position", flat=True)) == [
        1,
        2,
        3,
        4,
        5,
        6,
        7,
    ]
    appointment = ConsultationAppointment.objects.first()
    appointment.position = 8
    appointment.save(update_fields=["position"])

    assert list(ConsultationAppointment.objects.values_list("position", flat=True)) == [
        2,
        3,
        4,
        5,
        6,
        7,
        8,
    ]
