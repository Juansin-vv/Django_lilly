from django.db import models
from django.contrib.auth.models import User

class Training(models.Model):
    STATUS_CHOICES = (('P', 'Pendiente'), ('C', 'Completado'))
    status = models.CharField(max_length=1, choices=STATUS_CHOICES, default='P')
    created_at = models.DateTimeField(auto_now_add=True, null=True)
    updated_at = models.DateTimeField(auto_now=True, null=True)
    title = models.CharField(max_length=200, verbose_name="Título", help_text="Ej: Capacitación en Seguridad")
    description = models.TextField(verbose_name="Descripción")
    date = models.DateField(verbose_name="Fecha")
    duration = models.IntegerField(verbose_name="Duración (minutos)", help_text="Duración estimada en minutos")
    assigned_user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='trainings', verbose_name="Usuario Asignado")

    class Meta:
        verbose_name_plural = 'Trainings'

    def __str__(self):
        return f"{self.title} - {self.assigned_user.username}"
