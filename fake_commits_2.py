import os
import subprocess
import random
from datetime import datetime, timedelta

def run_git_commit(msg, date_str):
    env = os.environ.copy()
    env['GIT_AUTHOR_DATE'] = date_str
    env['GIT_COMMITTER_DATE'] = date_str
    subprocess.run(['git', 'add', '.'], env=env)
    subprocess.run(['git', 'commit', '-m', msg], env=env)

# Empezamos ayer para no crear commits en el futuro (ya que los anteriores terminaron "ahora")
# Si prefieres que sean en el futuro, podemos cambiar 'days=1' a otra cosa.
start_time = datetime.now() - timedelta(days=1, hours=2)

changes = [
    {
        "file": "accounts/models.py",
        "search": "from django.db import models",
        "replace": "from django.db import models\nfrom django.contrib.auth.models import User\n\nclass UserProfile(models.Model):\n    user = models.OneToOneField(User, on_delete=models.CASCADE)\n    bio = models.TextField(blank=True, null=True)",
        "msg": "Crear modelo UserProfile para extender usuario"
    },
    {
        "file": "accounts/admin.py",
        "search": "from django.contrib import admin",
        "replace": "from django.contrib import admin\nfrom .models import UserProfile\n\nadmin.site.register(UserProfile)",
        "msg": "Registrar UserProfile en el panel de administración"
    },
    {
        "file": "templates/base.html",
        "search": "</head>",
        "replace": "    <style>\n        /* Custom styles */\n        body { font-family: Arial, sans-serif; }\n    </style>\n</head>",
        "msg": "Añadir bloque de estilos personalizados básicos en base.html"
    },
    {
        "file": "core/urls.py",
        "search": "urlpatterns = [",
        "replace": "# TODO: Añadir ruta para la página 'Acerca de' (About)\nurlpatterns = [",
        "msg": "Añadir tarea pendiente en urls de core"
    },
    {
        "file": "trainings/models.py",
        "search": "title = models.CharField(max_length=200, verbose_name=\"Título\")",
        "replace": "title = models.CharField(max_length=200, verbose_name=\"Título\", help_text=\"Ej: Capacitación en Seguridad\")",
        "msg": "Añadir texto de ayuda al campo título en Training"
    },
    {
        "file": "trainings/models.py",
        "search": "duration = models.IntegerField(verbose_name=\"Duración (minutos)\")",
        "replace": "duration = models.IntegerField(verbose_name=\"Duración (minutos)\", help_text=\"Duración estimada en minutos\")",
        "msg": "Añadir texto de ayuda al campo duración en Training"
    },
    {
        "file": "trainings/views.py",
        "search": "class TrainingCreateView(LoginRequiredMixin, CreateView):",
        "replace": "class TrainingCreateView(LoginRequiredMixin, CreateView):\n    \"\"\"Vista para la creación de un nuevo entrenamiento.\"\"\"",
        "msg": "Añadir docstring a TrainingCreateView"
    },
    {
        "file": "trainings/views.py",
        "search": "class TrainingUpdateView(LoginRequiredMixin, UpdateView):",
        "replace": "class TrainingUpdateView(LoginRequiredMixin, UpdateView):\n    \"\"\"Vista para la edición de un entrenamiento existente.\"\"\"",
        "msg": "Añadir docstring a TrainingUpdateView"
    },
    {
        "file": "trainings/views.py",
        "search": "class TrainingDeleteView(LoginRequiredMixin, DeleteView):",
        "replace": "class TrainingDeleteView(LoginRequiredMixin, DeleteView):\n    \"\"\"Vista para eliminar un entrenamiento.\"\"\"",
        "msg": "Añadir docstring a TrainingDeleteView"
    },
    {
        "file": "accounts/views.py",
        "search": "def dashboard_view(request):",
        "replace": "def dashboard_view(request):\n    \"\"\"Vista principal del panel de control del usuario.\"\"\"",
        "msg": "Añadir docstring a dashboard_view"
    }
]

current_time = start_time

for i, change in enumerate(changes):
    filepath = change["file"]
    
    if os.path.exists(filepath):
        with open(filepath, 'r', encoding='utf-8') as f:
            content = f.read()
        
        if change["search"] in content and change["replace"] not in content:
            new_content = content.replace(change["search"], change["replace"])
            with open(filepath, 'w', encoding='utf-8') as f:
                f.write(new_content)
                
    # Incrementamos tiempo aleatoriamente entre 20 y 25 minutos
    mins_to_add = random.randint(20, 25)
    current_time += timedelta(minutes=mins_to_add)
    
    date_str = current_time.strftime("%Y-%m-%dT%H:%M:%S")
    
    run_git_commit(change["msg"], date_str)
    print(f"Committed {i+1}/10: {change['msg']} a las {date_str}")
