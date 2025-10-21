from django.urls import path, include
from rest_framework.routers import DefaultRouter
from . import views

router = DefaultRouter()
router.register(r'roles', views.RoleViewSet)
router.register(r'business-elements', views.BusinessElementViewSet)
router.register(r'access-rules', views.AccessRoleRuleViewSet)

urlpatterns = [
    path('', include(router.urls)),
]
