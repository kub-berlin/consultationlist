import copy

import pytest
from django.contrib.auth import get_user_model
from django.urls import reverse
from rest_framework.test import APIClient

from consultations.models import ConsultationAppointment


def create_test_json_appointment():
    jsonTestConsultationAppointment = {
        "date": "2026-05-03",
        "time": "12:15",
        "advice_seeker": "Steve",
        "consultant": "Joe",
        "language": "Fa",
        "concern": "Deportation",
    }
    return copy.copy(jsonTestConsultationAppointment)


def make_appointment(**overrides):
    return {**create_test_json_appointment(), **overrides}


@pytest.fixture
def user(db):
    return get_user_model().objects.create_user(username="tester", password="pw")


@pytest.fixture
def api_client(user):
    client = APIClient()
    client.force_authenticate(user=user)
    return client


@pytest.mark.django_db
def test_create_new_appointment(api_client):
    data = make_appointment()
    assert ConsultationAppointment.objects.filter(**data).count() == 0
    response = api_client.post(reverse("appointment-list"), data, format="json")
    assert response.status_code == 201
    assert ConsultationAppointment.objects.filter(**data).count() == 1
