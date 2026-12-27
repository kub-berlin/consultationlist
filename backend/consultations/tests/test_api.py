import copy

import pytest
from django.contrib.auth import get_user_model
from django.urls import reverse
from rest_framework.test import APIClient

from consultations.models import ConsultationAppointment
from consultations.tests.utils import create_batch_appointments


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


@pytest.mark.django_db
def test_reorder_appointments(api_client):
    create_batch_appointments(4)
    ids = list(ConsultationAppointment.objects.values_list("id", flat=True))
    response = api_client.get(reverse("appointment-list"))
    assert response.status_code == 200
    assert [row["id"] for row in response.json()] == ids
    assert [row["position"] for row in response.json()] == list(
        range(1, ConsultationAppointment.objects.count() + 1)
    )
    reordered_ids = [ids[2], ids[1], ids[3], ids[0]]
    response = api_client.put(
        reverse("appointment-order"), {"ids": reordered_ids}, format="json"
    )
    assert response.status_code == 200
    response = api_client.get(reverse("appointment-list"))
    assert response.status_code == 200
    assert [row["id"] for row in response.json()] == reordered_ids
    assert [row["position"] for row in response.json()] == list(
        range(1, ConsultationAppointment.objects.count() + 1)
    )
