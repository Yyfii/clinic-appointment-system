from django.db import models
import uuid
from employee.models import Employee
from pacient.models import Pacient

# Create your models here.


class ConsultationStatus(models.Model):
    '''
    Consultation status model: status_id, status('pendente', 'finalizada', 'reagendada', 'cancelada')
    '''
    class ConsultationStatusOption(models.TextChoices):
        PENDENT = 'pendente'
        DONE = 'finalizada'
        RESCHEDULED = 'reagendada'
        CANCELED = 'cancelada'
    
    status_id = models.UUIDField(primary_key=True, default=uuid.uuid4)
    status = models.CharField(max_length=20, choices=ConsultationStatusOption.choices, default=ConsultationStatusOption.PENDENT)

class Consultation(models.Model):
    '''
    Colsultation Information model: consultation_id, employee_id, pacient_id, reason, appointment_date, status_id.
    '''
    consultation_id = models.UUIDField(primary_key=True, default=uuid.uuid4)
    employee_id = models.ForeignKey(Employee,null= True, on_delete=models.SET_NULL)
    pacient_id = models.ForeignKey(Pacient,null=True, on_delete=models.SET_NULL)
    reason = models.CharField(max_length=1000)
    appointment_date = models.DateTimeField()
    status_id = models.ForeignKey(ConsultationStatus, null=True, on_delete=models.SET_NULL)

class ConsultationAction(models.Model):
    '''
    ConsultationAction(stores actions that the user can make on a consultation): action_id, action.
    '''
    class ConsultationActionOptions(models.TextChoices):
        CREATE = 'criou'
        EDIT = 'editou'
        CANCEL = 'cancelou'
        RESCHEDULE = 'remarcou'
        DELETE = 'deletou'
        CHANGE_STATUS = 'mudou o status'
    action_id = models.UUIDField(primary_key=True, default=uuid.uuid4)
    action = models.CharField(max_length=100, choices=ConsultationActionOptions.choices)

class ConsultationHistory(models.Model):
    '''
    ConsultationHistory(Stores the system´s audit): history_id, consultation_id, employee_id, action_id, created_at
    '''
    history_id = models.UUIDField(primary_key=True, default=uuid.uuid4)
    consultation_id = models.ForeignKey(Consultation, null=True, on_delete=models.SET_NULL)
    employee_id = models.ForeignKey(Employee, null=True, on_delete=models.SET_NULL)
    action_id = models.ForeignKey(ConsultationAction, null=True, on_delete=models.SET_NULL)
    created_at = models.DateTimeField(auto_now_add=True)
    
