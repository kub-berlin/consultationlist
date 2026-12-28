# Create your views here.


from rest_framework import permissions, viewsets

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
