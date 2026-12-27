import pytest

from consultations.models import ConsultationAppointment
from consultations.tests.utils import create_batch_appointments


@pytest.mark.django_db
def test_create_batch_appointments():
    assert ConsultationAppointment.objects.count() == 0
    create_batch_appointments(4)
    assert ConsultationAppointment.objects.count() == 4
    create_batch_appointments(3)
    assert ConsultationAppointment.objects.count() == 7
    assert (
        [
            time.isoformat()
            for time in ConsultationAppointment.objects.values_list("time", flat=True)
        ]
    ) == [
        "09:00:00",
        "09:45:00",
        "10:30:00",
        "11:15:00",
        "12:00:00",
        "12:45:00",
        "13:30:00",
    ]
