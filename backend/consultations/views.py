# Create your views here.


from rest_framework import permissions, viewsets
from rest_framework.decorators import action
from rest_framework.response import Response

from consultations.serializers import ConsultationAppointmentSerializer

from .models import ConsultationAppointment


class IsEditorOrReadOnly(permissions.BasePermission):
    def has_permission(self, request, view):
        if request.method in permissions.SAFE_METHODS:
            return True
        else:
            return request.user.groups.filter(name="editor").exists()


class ConsultationAppointmentViewSet(viewsets.ModelViewSet):
    queryset = ConsultationAppointment.objects.all()
    serializer_class = ConsultationAppointmentSerializer
    permission_classes = (
        permissions.IsAuthenticated,
        IsEditorOrReadOnly,
    )

    @action(detail=False, methods=["put"])
    def order(self, request):
        reordered_ids = request.data.get("ids") or []
        appointments_by_id = {
            appointment.pk: appointment
            for appointment in ConsultationAppointment.objects.all()
        }
        ids = list(appointments_by_id)
        if (len(ids) != len(reordered_ids)) or set(ids) != set(reordered_ids):
            return Response(status=409, data={"error": "id list invalid"})
        if ids == reordered_ids:
            return Response(status=200)

        changed_appointments = []
        for position, id in enumerate(reordered_ids, start=1):
            appointment = appointments_by_id[id]
            if appointment.position != position:
                appointment.position = position
                changed_appointments.append(appointment)

        ConsultationAppointment.objects.bulk_update(
            changed_appointments, fields=["position"]
        )
        return Response(status=200)
