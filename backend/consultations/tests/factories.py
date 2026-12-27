from datetime import datetime, time, timedelta

import factory
from django.utils import timezone

from consultations.models import ConsultationAppointment


class ConsultationAppointmentFactory(factory.django.DjangoModelFactory):
    class Meta:
        model = ConsultationAppointment

    date = factory.LazyFunction(timezone.localdate)

    @classmethod
    def _create(cls, model_class, *args, **kwargs):
        if "time" not in kwargs:
            day = kwargs["date"]
            appointments = cls._get_manager(model_class)
            while True:
                latest = (
                    appointments.filter(date=day)
                    .order_by("-time")
                    .values_list("time", flat=True)
                    .first()
                )
                if latest is None:
                    slot = datetime.combine(day, time(9, 0))
                    break
                slot = datetime.combine(day, latest) + timedelta(minutes=45)
                if slot.date() == day:
                    break
                day = slot.date()
            kwargs.update(date=slot.date(), time=slot.time())
        return super()._create(model_class, *args, **kwargs)
