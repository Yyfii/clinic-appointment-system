from django.contrib import admin
from .models import Consultation, ConsultationAction, ConsultationHistory, ConsultationStatus

# Register your models here.
admin.site.register(Consultation)
admin.site.register(ConsultationAction)
admin.site.register(ConsultationHistory)
admin.site.register(ConsultationStatus)