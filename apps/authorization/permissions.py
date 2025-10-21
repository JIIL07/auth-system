from rest_framework.permissions import BasePermission
from .models import AccessRoleRule, BusinessElement


def check_permission(user, resource_name, action, resource_obj=None):
    if not user or not user.is_active:
        return False
    
    try:
        role = user.role
        if not role:
            return False
        
        element = BusinessElement.objects.get(name=resource_name)
        rule = AccessRoleRule.objects.get(role=role, element=element)
        
        if action in ['read', 'update', 'delete']:
            if getattr(rule, f"{action}_all_permission"):
                return True
            
            if getattr(rule, f"{action}_permission"):
                if resource_obj and hasattr(resource_obj, 'owner'):
                    return resource_obj.owner == user
                return True
            
            return False
        
        elif action == 'create':
            return rule.create_permission
        
        return False
    
    except (BusinessElement.DoesNotExist, AccessRoleRule.DoesNotExist):
        return False


class HasResourcePermission(BasePermission):
    def has_permission(self, request, view):
        if not request.user or not request.user.is_authenticated:
            return False
        
        action = view.action
        if action == 'create':
            return check_permission(request.user, 'products', 'create')
        elif action in ['update', 'partial_update']:
            return check_permission(request.user, 'products', 'update')
        elif action == 'destroy':
            return check_permission(request.user, 'products', 'delete')
        else:
            return True
    
    def has_object_permission(self, request, view, obj):
        if not request.user or not request.user.is_authenticated:
            return False
        
        action = view.action
        if action in ['update', 'partial_update']:
            return check_permission(request.user, 'products', 'update', obj)
        elif action == 'destroy':
            return check_permission(request.user, 'products', 'delete', obj)
        else:
            return True


class IsAdmin(BasePermission):
    def has_permission(self, request, view):
        return (request.user and 
                request.user.is_authenticated and 
                request.user.is_active and 
                request.user.role and 
                request.user.role.name == 'admin')
