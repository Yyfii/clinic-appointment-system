from django.contrib import admin
from .models import EmployeePermission, EmployeeRole, EmployeeAddress, Employee, EmployeeSpecializationsList, EmployeeSpecialization

admin.site.register(EmployeePermission)
admin.site.register(EmployeeRole)
admin.site.register(EmployeeAddress)
admin.site.register(Employee)
admin.site.register(EmployeeSpecializationsList)
admin.site.register(EmployeeSpecialization)



# Register your models here.
