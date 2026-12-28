import copy

import pytest
from django.contrib.auth import get_user_model
from django.contrib.auth.models import Group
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
def api_client_editor(user):
    client = APIClient()
    user.groups.add(Group.objects.get(name="editor"))
    client.force_authenticate(user=user)
    return client


@pytest.fixture
def api_client_viewer(user):
    client = APIClient()
    client.force_authenticate(user=user)
    return client


@pytest.mark.django_db
def test_create_new_appointment(api_client_editor):
    data = make_appointment()
    assert ConsultationAppointment.objects.filter(**data).count() == 0
    response = api_client_editor.post(reverse("appointment-list"), data, format="json")
    assert response.status_code == 201
    assert ConsultationAppointment.objects.filter(**data).count() == 1


@pytest.mark.django_db
def test_manual_ordering_is_not_exposed(api_client_editor):
    create_batch_appointments(1)
    response = api_client_editor.get(reverse("appointment-list"))
    assert response.status_code == 200
    assert "position" not in response.json()[0]

    response = api_client_editor.put(
        "/api/v1/appointment/order/", {"ids": []}, format="json"
    )
    assert response.status_code == 404


@pytest.mark.django_db
def test_viewer_can_only_view(api_client_viewer):
    create_batch_appointments(4)
    anonClient = APIClient()
    response = anonClient.get(reverse("appointment-list"))
    assert response.status_code == 403

    response = api_client_viewer.get(reverse("appointment-list"))
    assert response.status_code == 200
    assert len(response.json()) == 4

    appointment = ConsultationAppointment.objects.first()
    response = api_client_viewer.get(
        reverse("appointment-detail", args=[appointment.pk])
    )
    assert response.status_code == 200
    assert response.json()["id"] == appointment.pk

    # create
    data = make_appointment()
    response = api_client_viewer.post(reverse("appointment-list"), data, format="json")
    assert response.status_code == 403

    # update
    response = api_client_viewer.put(
        reverse("appointment-detail", args=[appointment.pk]),
        {"advice_seeker": "Jack"},
        format="json",
    )
    assert response.status_code == 403

    # delete
    response = api_client_viewer.delete(
        reverse("appointment-detail", args=[appointment.pk])
    )
    assert response.status_code == 403
