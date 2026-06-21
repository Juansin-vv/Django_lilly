from django.shortcuts import render
from django.urls import reverse_lazy
from django.views.generic import ListView, CreateView, UpdateView, DeleteView
from django.contrib.auth.mixins import LoginRequiredMixin
from .models import Training

class TrainingListView(LoginRequiredMixin, ListView):
    """Vista para listar los entrenamientos disponibles."""
    model = Training
    template_name = 'trainings/training_list.html'
    context_object_name = 'trainings'
    ordering = ['-date']
    paginate_by = 10

class TrainingCreateView(LoginRequiredMixin, CreateView):
    """Vista para la creación de un nuevo entrenamiento."""
    model = Training
    template_name = 'trainings/training_form.html'
    fields = ['title', 'description', 'date', 'duration', 'assigned_user']
    success_url = reverse_lazy('training_list')

class TrainingUpdateView(LoginRequiredMixin, UpdateView):
    """Vista para la edición de un entrenamiento existente."""
    model = Training
    template_name = 'trainings/training_form.html'
    fields = ['title', 'description', 'date', 'duration', 'assigned_user']
    success_url = reverse_lazy('training_list')

class TrainingDeleteView(LoginRequiredMixin, DeleteView):
    """Vista para eliminar un entrenamiento."""
    model = Training
    template_name = 'trainings/training_confirm_delete.html'
    success_url = reverse_lazy('training_list')
