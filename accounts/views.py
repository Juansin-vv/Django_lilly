from django.shortcuts import render, redirect
from django.contrib.auth import login
from django.contrib.auth.decorators import login_required
from django.contrib.auth.models import User
from django.contrib.auth.views import LoginView, LogoutView
from django.contrib import messages
from django.core.paginator import Paginator
from .models import UserProfile
from .forms import CustomUserCreationForm


def _is_admin(user):
    """Verifica si el usuario tiene rol de administrador."""
    if user.is_superuser:
        return True
    if hasattr(user, 'userprofile') and user.userprofile.role == 'admin':
        return True
    return False


class CustomLoginView(LoginView):
    """Vista de login personalizada con mensajes de éxito y error."""
    template_name = 'accounts/login.html'
    
    def form_valid(self, form):
        messages.success(self.request, f'🔑 ¡Inicio de sesión exitoso! Bienvenido de nuevo, {form.get_user().username}.')
        return super().form_valid(form)
        
    def form_invalid(self, form):
        messages.error(self.request, '❌ Error al iniciar sesión. Por favor, verifica tu usuario y contraseña.')
        return super().form_invalid(form)


class CustomLogoutView(LogoutView):
    """Vista de logout personalizada con mensaje de despedida."""
    next_page = 'login'
    
    def dispatch(self, request, *args, **kwargs):
        messages.info(request, '👋 Has cerrado sesión correctamente. ¡Hasta pronto!')
        return super().dispatch(request, *args, **kwargs)


def register_view(request):
    """Vista para manejar el registro de nuevos usuarios con mensajes."""
    if request.method == 'POST':
        form = CustomUserCreationForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            messages.success(request, f'🎉 ¡Registro exitoso! Bienvenido a Tone Trainer, {user.username}.')
            return redirect('dashboard')
        else:
            messages.error(request, '⚠️ Hubo un error en el registro. Verifica que la contraseña sea segura y los campos estén correctos.')
    else:
        form = CustomUserCreationForm()
    return render(request, 'accounts/register.html', {'form': form})



@login_required
def dashboard_view(request):
    """Vista principal del panel de control del usuario con paginación."""
    users_list = User.objects.select_related('userprofile').all().order_by('id')
    paginator = Paginator(users_list, 10)  # Paginación de 10 usuarios
    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)
    
    return render(request, 'accounts/dashboard.html', {
        'users': page_obj,  # El objeto de la página actúa como iterable de los usuarios
        'page_obj': page_obj,
        'is_paginated': page_obj.has_other_pages(),
        'is_admin': _is_admin(request.user),
    })


@login_required
def admin_create_user_view(request):
    """Vista para que un administrador cree nuevos usuarios con un rol asignado."""
    if not _is_admin(request.user):
        messages.error(request, '🚫 No tienes permisos de administrador para realizar esta acción.')
        return redirect('dashboard')

    if request.method == 'POST':
        form = CustomUserCreationForm(request.POST)
        role = request.POST.get('role', 'user')
        if form.is_valid():
            user = form.save()
            # Asignar el rol al perfil del usuario creado
            if hasattr(user, 'userprofile'):
                user.userprofile.role = role
                user.userprofile.save()
            else:
                UserProfile.objects.create(user=user, role=role)
            # Si el rol es admin, darle permisos de staff
            if role == 'admin':
                user.is_staff = True
                user.save()
            messages.success(request, f'👤 Usuario "{user.username}" creado exitosamente con rol "{role}".')
            return redirect('dashboard')
        else:
            messages.error(request, '⚠️ No se pudo crear el usuario. Verifica los errores del formulario (ej: contraseña muy corta o simple).')
    else:
        form = CustomUserCreationForm()

    return render(request, 'accounts/admin_create_user.html', {
        'form': form,
        'role_choices': UserProfile.ROLE_CHOICES if hasattr(UserProfile, 'ROLE_CHOICES') else [('admin', 'Administrador'), ('user', 'Usuario Estándar')],
    })


