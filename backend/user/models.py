from django.db import models
from django.contrib.auth.models import AbstractUser
from employee.models import Employee, EmployeePermission
import uuid

# Create your models here.
# inherites AbstractUser
class User(AbstractUser):
    '''
    custom user model that extends Django´s default User.
    default fields: username, password, email, is_active
    '''
    employee_id = models.OneToOneField(
        Employee,
        null=True,
        on_delete=models.SET_NULL
    )

class UserPermission(models.Model):
    user_permisison_id = models.UUIDField(primary_key=True, default=uuid.uuid4)
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    permision = models.ForeignKey(EmployeePermission, on_delete=models.CASCADE)




