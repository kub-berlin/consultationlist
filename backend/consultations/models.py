from django.db import models
from django.utils.translation import gettext_lazy as _


class ConsultationAppointment(models.Model):
    class Meta:
        ordering = "position", "date", "time", "pk"

    date = models.DateField(_("Datum"))
    time = models.TimeField(_("Uhrzeit"))
    advice_seeker = models.CharField(_("Ratsuchende*r"), max_length=255)
    consultant = models.CharField(_("Berater"), max_length=255)
    language = models.CharField(_("Sprache"), max_length=255)
    concern = models.TextField(_("Anliegen"), null=True, blank=True)
    comment = models.TextField(_("Anmerkung"), null=True, blank=True)
    first_time = models.BooleanField(_("Erste Beratung"), default=True)
    position = models.IntegerField(default=0)

    def save(self, *args, **kwargs):
        if self._state.adding and self.position == 0:
            last = type(self).objects.aggregate(
                maxposition=models.Max("position", default=0)
            )
            self.position = last["maxposition"] + 1
        return super().save(*args, **kwargs)
