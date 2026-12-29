from django.db import models
from django.core.validators import FileExtensionValidator
from django.utils import timezone
from django.core.exceptions import ValidationError
from django.urls import reverse
# Create your models here.
# ■	reason doit être de type TextField.
# ■	prescription doit être de type FileField 
# (pièce jointe scannée, déposée par le médecin après la consultation) 
# : elle est donc facultative (blank=True),
# avec upload_to='prescriptions/' et 
# un validator limitant l'extension à .pdf (FileExtensionValidator). 
# Configurer MEDIA_URL et MEDIA_ROOT dans settings.py.
class Status(models.TextChoices):
    PENDING= 'PENDING','En attente',
    CONFIRMED= 'CONFIRMED', 'confirmé',
    CANCELLED= 'CANCELLED', 'annulé'
class Appointment(models.Model):
    reason=models.TextField()
    appointment_date=models.DateTimeField(default=timezone.localdate)
    prescription=models.FileField(blank=True,
        upload_to='prescriptions/',
        validators=[FileExtensionValidator(allowed_extensions=['pdf'])],
        )
    status=models.CharField(choices=Status.choices,
                            default=Status.PENDING)
    duration_minutes=models.PositiveIntegerField(default=30)
    created_at=models.DateTimeField(auto_now_add=True)
    updated_at=models.DateTimeField(auto_now=True) 

    patient=models.ForeignKey('AccountApp.Patient',
                              on_delete=models.CASCADE,
                              related_name='appointment')
    doctor=models.ForeignKey('AccountApp.Doctor',
                              on_delete=models.CASCADE,
                               related_name='appointment')
    def get_absolute_url(self):
        return reverse('detail_rdv_generique', args=[self.pk])


    class Meta:
        verbose_name="Rendez-vous",
        verbose_name_plural="Rendez-vous"
       