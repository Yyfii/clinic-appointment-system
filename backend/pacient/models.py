from django.db import models
import uuid

# Create your models here.
class Pacient(models.Model):
    '''
    Pacient Information model: pacient_id, name, date of birth, gender, cpf, phone number, email and address.
    '''
    class GenderOption(models.TextChoices):
        FEMALE = 'Feminino'
        MALE = 'Masculino'
        OTHER = 'Prefiro não responder'
    paciente_id = models.UUIDField(primary_key=True, default=uuid.uuid4)
    name = models.CharField(max_length=100)
    date_of_birth = models.DateField()
    gender = models.CharField(max_length=100, choices=GenderOption.choices, default=GenderOption.OTHER)
    cpf = models.CharField(max_length=20)
    phone_number = models.CharField(max_length=20)
    email = models.EmailField()
    address = models.CharField(max_length=200)
