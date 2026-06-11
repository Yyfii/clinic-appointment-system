from django.db import models
import uuid
from pathlib import Path
import json

# Create your models here.

# importing residence type
def load_resident_types():
    DATA_FILE = Path(__file__).resolve().parent / 'data' / 'resident_type.json'
    with open(DATA_FILE, encoding='utf-8') as f:
        return json.load(f)
    
#Role Permission
class EmployeePermission(models.Model):
    '''
    This is a model that has the objective to store the user´s permission over the system.
    '''
    class EmployeePermissionsList(models.TextChoices):
        READ_CONSULTATION = 'Ver tabela de agendamento'
        CREATE_CONSULTATION = 'Realizar agendamento'
        EDIT_CONSULTATION = 'Editar agendamento'
        DELETE_CONSULTATION = 'Excluir agendamento'
        READ_PACIENT = 'Ver pacientes cadastrados'
        EDIT_PACIENT = 'Editar pacient'
        DELETE_PACIENT = 'Excluir registros de pacientes'
        CREATE_EMPLOYEE = 'Cadastrar funcionário'
        EDIT_EMPLOYEE = 'Editar registro de funcionário'
        DELETE_EMPLOYEE = 'Excluir registro de funcionários'
        EDIT_PERMISSIONS = 'Editar permissões'

    permission_id = models.UUIDField(primary_key=True, default=uuid.uuid4)
    permission = models.CharField(max_length=300, choices=EmployeePermissionsList.choices, default=EmployeePermissionsList.READ_CONSULTATION)


class EmployeeRole(models.Model):
    '''
    Role model: role_id, role
    '''
            
    class EmployeeRoleOptions(models.TextChoices):
        ADMIN = 'Administrador'
        MALE_DOCTOR = 'Doutor'
        FEMALE_DOCTOR = 'Doutora'
        ATTENDENT = 'Atendente'

    role_id = models.UUIDField(primary_key=True, default=uuid.uuid4)
    role = models.CharField(max_length=40, choices=EmployeeRoleOptions.choices, default=EmployeeRoleOptions.ATTENDENT)
    permissions = models.ManyToManyField(EmployeePermission)
    
  

class EmployeeAddress(models.Model):
    '''
    Employee Address information:  address_id, zip code, type of residence, street, number, complemento
    '''

    address_id = models.UUIDField(primary_key=True, default=uuid.uuid4)
    zip_code = models.CharField(max_length=20)
    RESIDENCE_TYPES = load_resident_types()
    residence_type = models.CharField(
        max_length=50,
        choices=[(k, v) for k, v in RESIDENCE_TYPES.items()]
    )
    street = models.CharField(max_length=40)
    number = models.CharField(max_length=100)
    complement = models.CharField(max_length=1000)

class Employee(models.Model):
    '''
    Employee model: employee_id, name, date_of_birth, role_id, crm, cpf, phone_number, email, address, is_active, photo, created_at.
    '''
    class GenderOption(models.TextChoices):
        FEMALE = 'Feminino'
        MALE = 'Masculino'
        OTHER = 'Prefiro não responder'
    employee_id = models.UUIDField(primary_key=True, default=uuid.uuid4)
    name = models.CharField(max_length=100)
    date_of_birth = models.DateField()
    gender = models.CharField(max_length=100, choices=GenderOption.choices, default=GenderOption.OTHER)
    role_id = models.ForeignKey(EmployeeRole,null=True, on_delete=models.SET_NULL)
    crm = models.CharField(max_length=40)
    crm_is_verified = models.BooleanField(default=False)
    cpf = models.CharField(max_length=15)
    phone_number = models.CharField(max_length=20)
    email = models.EmailField()
    photo = models.ImageField()
    address = models.ForeignKey(EmployeeAddress, null=True, on_delete=models.SET_NULL) # IS IT POSSIBLE TO STORE IN HERRE, THE POSTAL CODE, LOGRADOURO, RUA, NÚMERO E COMPLEMENTO?
    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)


# Model that connects EmployeePermission and EmployeeRole
'''
INSTEAD OF THIS:
class EmployeeRolePermission(models.Model):
    ''
    It´s a man-in-the-middle model that conects the EmployeeRole model and the EmployeePermission.
    ''
    role_id = models.ManyToManyField(EmployeeRole, null=True, on_delete=models.SET_NULL)
    permission_id = models.ManyToManyField(EmployeePermission, null=True, on_delete=models.SET_DEFAULT)

I USED THIS IN THE EmployeeRole model:

permissions = models.ManyToManyField(EmployeePermission)
'''


# EmployeeSpecialization
class EmployeeSpecializationsList(models.Model):
    '''
    EmployeeSpecialization: specialization_id, specialization.
    '''
    specialization_id = models.UUIDField(primary_key=True, default=uuid.uuid4)
    specialization = models.CharField(max_length=100)
class EmployeeSpecialization(models.Model):
    '''
    Employee Specialization: employee_id, specialization_id.
    '''
    employee_specialization_id = models.UUIDField(primary_key=True, default=uuid.uuid4)
    employee_id = models.ForeignKey(Employee, null=True, on_delete = models.SET_NULL)
    specialization_id = models.ForeignKey(EmployeeSpecializationsList, null=True, on_delete = models.SET_NULL)


