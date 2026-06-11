from django.db import models
import uuid
from employee.models import Employee
from user.models import User
from consultation.models import Consultation

# Create your models here.
# Store username and password securely

class Notification(models.Model):
    '''
    Notification model: notification_id, 
    '''
    class ActionOption(models.TextChoices):
        CREATE = "criou"
        EDIT = "editou"
        CANCEL = "cancelou"
        DELETE = "excluiu"


    notification_id = models.UUIDField(primary_key=True, default=uuid.uuid4)
    actor = models.ForeignKey(User,null=True, on_delete=models.SET_NULL) #  user_id
    # funcionario_id, do médico selecionado na consulta
    receiver = models.ForeignKey(Employee,null=True, on_delete=models.SET_NULL) 
    action = models.CharField(
        max_length=10,
        choices=ActionOption,
        default=ActionOption.CREATE)
    consulta = models.ForeignKey(Consultation,null=True, on_delete=models.SET_NULL) # consulta_id
    read = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)