from django.urls import path
from . import views

# Rutas de la aplicación accounts
urlpatterns = [
    path('login/', views.CustomLoginView.as_view(), name='login'),
    path('logout/', views.CustomLogoutView.as_view(), name='logout'),
    path('register/', views.register_view, name='register'),
    path('dashboard/', views.dashboard_view, name='dashboard'),
    path('admin/create-user/', views.admin_create_user_view, name='admin_create_user'),
]


