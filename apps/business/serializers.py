from rest_framework import serializers
from .models import Product


class ProductSerializer(serializers.ModelSerializer):
    owner_name = serializers.CharField(source='owner.email', read_only=True)
    
    class Meta:
        model = Product
        fields = ['id', 'name', 'price', 'owner', 'owner_name', 'created_at', 'updated_at']
        read_only_fields = ['id', 'owner', 'created_at', 'updated_at']
