from django.test import TestCase
from django.urls import reverse
from rest_framework.test import APITestCase
from rest_framework import status
from .models import Product
from apps.authentication.models import User, Role
from apps.authorization.models import BusinessElement, AccessRoleRule


class ProductAPITest(APITestCase):
    def setUp(self):
        self.role = Role.objects.create(name='user', description='Test role')
        self.user = User.objects.create(
            email='test@example.com',
            first_name='Test',
            last_name='User'
        )
        self.user.set_password('testpass123')
        self.user.role = self.role
        self.user.save()
        
        self.element = BusinessElement.objects.create(
            name='products',
            resource_type='Product',
            description='Test element'
        )
        
        self.rule = AccessRoleRule.objects.create(
            role=self.role,
            element=self.element,
            read_permission=True,
            create_permission=True
        )
        
        self.product = Product.objects.create(
            name='Test Product',
            price=100.00,
            owner=self.user
        )

    def test_get_products(self):
        url = reverse('product-list')
        self.client.force_authenticate(user=self.user)
        response = self.client.get(url)
        self.assertEqual(response.status_code, status.HTTP_200_OK)

    def test_create_product(self):
        url = reverse('product-list')
        self.client.force_authenticate(user=self.user)
        data = {
            'name': 'New Product',
            'price': 200.00
        }
        response = self.client.post(url, data, format='json')
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)