from rest_framework import viewsets, status
from rest_framework.decorators import action
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated
from .models import Product
from .serializers import ProductSerializer
from apps.authorization.permissions import HasResourcePermission, check_permission


class ProductViewSet(viewsets.ModelViewSet):
    queryset = Product.objects.all()
    serializer_class = ProductSerializer
    permission_classes = [IsAuthenticated]
    
    def get_queryset(self):
        user = self.request.user
        if check_permission(user, 'products', 'read_all'):
            return Product.objects.all()
        elif check_permission(user, 'products', 'read'):
            return Product.objects.filter(owner=user)
        else:
            return Product.objects.none()
    
    def get_permissions(self):
        if self.action == 'list':
            permission_classes = [IsAuthenticated]
        elif self.action == 'create':
            permission_classes = [IsAuthenticated, HasResourcePermission]
        elif self.action in ['update', 'partial_update']:
            permission_classes = [IsAuthenticated, HasResourcePermission]
        elif self.action == 'destroy':
            permission_classes = [IsAuthenticated, HasResourcePermission]
        else:
            permission_classes = [IsAuthenticated]
        
        return [permission() for permission in permission_classes]
    
    def perform_create(self, serializer):
        serializer.save(owner=self.request.user)
    
    def get_serializer_context(self):
        context = super().get_serializer_context()
        context['user'] = self.request.user
        return context