from django.shortcuts import render
from django.urls import reverse_lazy
from django.views.generic import ListView, CreateView, UpdateView, DeleteView
from django.contrib.auth.mixins import LoginRequiredMixin
from django.contrib.messages.views import SuccessMessageMixin
from django.contrib import messages
from accounts.mixins import AdminRoleRequiredMixin
from .models import Training


def _is_admin(user):
    """Verifica si el usuario tiene rol de administrador."""
    if user.is_superuser:
        return True
    if hasattr(user, 'userprofile') and user.userprofile.role == 'admin':
        return True
    return False


class TrainingListView(LoginRequiredMixin, ListView):
    """Vista para listar los entrenamientos disponibles."""
    model = Training
    template_name = 'trainings/training_list.html'
    context_object_name = 'trainings'
    ordering = ['-date']
    paginate_by = 10

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['is_admin'] = _is_admin(self.request.user)
        return context


class TrainingCreateView(SuccessMessageMixin, AdminRoleRequiredMixin, CreateView):
    """Vista para la creación de un nuevo entrenamiento. Solo administradores."""
    model = Training
    template_name = 'trainings/training_form.html'
    fields = ['title', 'description', 'date', 'duration', 'assigned_user']
    success_url = reverse_lazy('training_list')
    success_message = '✅ Entrenamiento "%(title)s" creado exitosamente.'


class TrainingUpdateView(SuccessMessageMixin, AdminRoleRequiredMixin, UpdateView):
    """Vista para la edición de un entrenamiento existente. Solo administradores."""
    model = Training
    template_name = 'trainings/training_form.html'
    fields = ['title', 'description', 'date', 'duration', 'assigned_user']
    success_url = reverse_lazy('training_list')
    success_message = '✏️ Entrenamiento "%(title)s" actualizado exitosamente.'


class TrainingDeleteView(AdminRoleRequiredMixin, DeleteView):
    """Vista para eliminar un entrenamiento. Solo administradores."""
    model = Training
    template_name = 'trainings/training_confirm_delete.html'
    success_url = reverse_lazy('training_list')

    def delete(self, request, *args, **kwargs):
        """Sobrescribe delete para añadir un mensaje de éxito personalizado."""
        training = self.get_object()
        messages.success(request, f'🗑️ Entrenamiento "{training.title}" eliminado correctamente.')
        return super().delete(request, *args, **kwargs)
