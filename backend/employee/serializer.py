from rest_framework import serializers
from .models import EmployeePermission, EmployeeRole, EmployeeAddress, Employee, EmployeeSpecializationsList, EmployeeSpecialization

class EmployeePermissionSerializer(serializers.ModelSerializer):
    # define the origin model and the fields to be serialized
    class Meta:
        model = EmployeePermission
        fields = ['permission_id', 'permission']

class EmployeeRoleSerializer(serializers.ModelSerializer):
    class Meta:
        model = EmployeeRole
        fields = ['role_id', 'role']

class EmployeeAddressSerializer(serializers.ModelSerializer):
    class Meta:
        model = EmployeeAddress
        fields = ['address_id', 'zip_code', 'residence_type', 'street', 'number', 'complement']

class EmployeeSerializer(serializers.ModelSerializer):
    class Meta:
        model = Employee
        fields = ['employee_id', 'name', 'date_of_birth', 'gender', 'role_id', 'crm', 'crm_is_verified', 'cpf', 'phone_number', 'email', 'photo', 'address', 'is_active', 'created_at']

class EmployeeSpecializationsListSerializer(serializers.ModelSerializer):
    class Meta:
        model = EmployeeSpecializationsList
        fields = ['specialization_id', 'specialization']

class EmployeeSpecializationSerializer(serializers.ModelSerializer):
    class Meta:
        model = EmployeeSpecialization
        fields = ['employee_specialization_id', 'employee_id', 'specialization_id']


