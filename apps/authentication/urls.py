from django.urls import path
from . import views

urlpatterns = [
    path('register/', views.register, name='register'),
    path('login/', views.login, name='login'),
    path('logout/', views.logout, name='logout'),
    path('me/', views.me, name='me'),
    path('me/update/', views.update_profile, name='update_profile'),
    path('me/delete/', views.delete_account, name='delete_account'),
]
