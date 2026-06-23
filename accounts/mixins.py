from django.contrib.auth.mixins import AccessMixin
from django.shortcuts import redirect
from django.contrib import messages

class AdminRoleRequiredMixin(AccessMixin):
    """Verify that the current user has an 'admin' role."""
    def dispatch(self, request, *args, **kwargs):
        if not request.user.is_authenticated:
            return self.handle_no_permission()
        
        is_admin = False
        if hasattr(request.user, 'userprofile') and request.user.userprofile.role == 'admin':
            is_admin = True
        elif request.user.is_superuser:
            is_admin = True
            
        if not is_admin:
            messages.error(request, 'No tienes permisos de administrador para realizar esta acción.')
            return redirect('training_list')
            
        return super().dispatch(request, *args, **kwargs)
