from rest_framework import serializers
from .models import BusinessElement, AccessRoleRule
from apps.authentication.models import Role


class RoleSerializer(serializers.ModelSerializer):
    class Meta:
        model = Role
        fields = ['id', 'name', 'description']


class BusinessElementSerializer(serializers.ModelSerializer):
    class Meta:
        model = BusinessElement
        fields = ['id', 'name', 'resource_type', 'description']


class AccessRoleRuleSerializer(serializers.ModelSerializer):
    role_name = serializers.CharField(source='role.name', read_only=True)
    element_name = serializers.CharField(source='element.name', read_only=True)
    
    class Meta:
        model = AccessRoleRule
        fields = [
            'id', 'role', 'element', 'role_name', 'element_name',
            'read_permission', 'read_all_permission', 'create_permission',
            'update_permission', 'update_all_permission', 'delete_permission',
            'delete_all_permission'
        ]
