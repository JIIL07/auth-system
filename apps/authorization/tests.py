from django.test import TestCase
from .models import Role, BusinessElement, AccessRoleRule
from .permissions import check_permission
from apps.authentication.models import User


class PermissionTest(TestCase):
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

    def test_check_permission(self):
        self.assertTrue(check_permission(self.user, 'products', 'read'))
        self.assertTrue(check_permission(self.user, 'products', 'create'))
        self.assertFalse(check_permission(self.user, 'products', 'delete'))

    def test_invalid_resource(self):
        self.assertFalse(check_permission(self.user, 'invalid', 'read'))

    def test_inactive_user(self):
        self.user.is_active = False
        self.user.save()
        self.assertFalse(check_permission(self.user, 'products', 'read'))