from rest_framework import viewsets, status
from rest_framework.decorators import action
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated
from .models import BusinessElement, AccessRoleRule
from .serializers import RoleSerializer, BusinessElementSerializer, AccessRoleRuleSerializer
from apps.authentication.models import Role
from .permissions import IsAdmin


class RoleViewSet(viewsets.ReadOnlyModelViewSet):
    queryset = Role.objects.all()
    serializer_class = RoleSerializer
    permission_classes = [IsAuthenticated, IsAdmin]


class BusinessElementViewSet(viewsets.ReadOnlyModelViewSet):
    queryset = BusinessElement.objects.all()
    serializer_class = BusinessElementSerializer
    permission_classes = [IsAuthenticated, IsAdmin]


class AccessRoleRuleViewSet(viewsets.ModelViewSet):
    queryset = AccessRoleRule.objects.all()
    serializer_class = AccessRoleRuleSerializer
    permission_classes = [IsAuthenticated, IsAdmin]
    
    def get_queryset(self):
        queryset = AccessRoleRule.objects.select_related('role', 'element')
        role_id = self.request.query_params.get('role_id')
        element_id = self.request.query_params.get('element_id')
        
        if role_id:
            queryset = queryset.filter(role_id=role_id)
        if element_id:
            queryset = queryset.filter(element_id=element_id)
        
        return queryset