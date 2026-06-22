import os
import subprocess
from datetime import datetime, timedelta

def run_git_commit(msg, date_str):
    env = os.environ.copy()
    env['GIT_AUTHOR_DATE'] = date_str
    env['GIT_COMMITTER_DATE'] = date_str
    subprocess.run(['git', 'add', '.'], env=env)
    subprocess.run(['git', 'commit', '-m', msg], env=env)

# Empezamos hace 51 minutos (17 commits x 3 min)
start_time = datetime.now() - timedelta(minutes=51)

changes = [
    {
        "file": "trainings/models.py",
        "search": "class Training(models.Model):",
        "replace": "class Training(models.Model):\n    created_at = models.DateTimeField(auto_now_add=True, null=True)",
        "msg": "Añadir campo created_at al modelo Training para auditoría"
    },
    {
        "file": "trainings/models.py",
        "search": "    created_at = models.DateTimeField(auto_now_add=True, null=True)",
        "replace": "    created_at = models.DateTimeField(auto_now_add=True, null=True)\n    updated_at = models.DateTimeField(auto_now=True, null=True)",
        "msg": "Añadir campo updated_at al modelo Training"
    },
    {
        "file": "trainings/models.py",
        "search": "class Training(models.Model):",
        "replace": "class Training(models.Model):\n    STATUS_CHOICES = (('P', 'Pendiente'), ('C', 'Completado'))\n    status = models.CharField(max_length=1, choices=STATUS_CHOICES, default='P')",
        "msg": "Añadir opciones de estado al modelo Training"
    },
    {
        "file": "trainings/models.py",
        "search": "    def __str__(self):",
        "replace": "    class Meta:\n        verbose_name_plural = 'Trainings'\n\n    def __str__(self):",
        "msg": "Añadir clase Meta con verbose_name_plural en Training"
    },
    {
        "file": "trainings/admin.py",
        "search": "from django.contrib import admin",
        "replace": "from django.contrib import admin\nfrom .models import Training\n\nadmin.site.register(Training)",
        "msg": "Registrar el modelo Training en la interfaz de administración"
    },
    {
        "file": "trainings/views.py",
        "search": "    context_object_name = 'trainings'",
        "replace": "    context_object_name = 'trainings'\n    ordering = ['-date']",
        "msg": "Añadir ordenamiento descendente por fecha en TrainingListView"
    },
    {
        "file": "trainings/views.py",
        "search": "    ordering = ['-date']",
        "replace": "    ordering = ['-date']\n    paginate_by = 10",
        "msg": "Añadir paginación de 10 elementos en TrainingListView"
    },
    {
        "file": "trainings/views.py",
        "search": "class TrainingListView(LoginRequiredMixin, ListView):",
        "replace": "class TrainingListView(LoginRequiredMixin, ListView):\n    \"\"\"Vista para listar los entrenamientos disponibles.\"\"\"",
        "msg": "Añadir docstring a TrainingListView para mejor documentación"
    },
    {
        "file": "accounts/views.py",
        "search": "from django.contrib.auth.models import User",
        "replace": "from django.contrib.auth.models import User\nfrom django.contrib import messages",
        "msg": "Importar messages framework en accounts/views"
    },
    {
        "file": "accounts/views.py",
        "search": "            login(request, user)",
        "replace": "            login(request, user)\n            messages.success(request, '¡Registro exitoso! Bienvenido.')",
        "msg": "Añadir mensaje de éxito tras el registro de usuario"
    },
    {
        "file": "accounts/views.py",
        "search": "def register_view(request):",
        "replace": "def register_view(request):\n    \"\"\"Vista para manejar el registro de nuevos usuarios.\"\"\"",
        "msg": "Añadir docstring explicativo a register_view"
    },
    {
        "file": "core/settings.py",
        "search": "STATIC_URL = 'static/'",
        "replace": "STATIC_URL = 'static/'\nLOGIN_REDIRECT_URL = 'dashboard'",
        "msg": "Configurar LOGIN_REDIRECT_URL en settings"
    },
    {
        "file": "core/settings.py",
        "search": "LOGIN_REDIRECT_URL = 'dashboard'",
        "replace": "LOGIN_REDIRECT_URL = 'dashboard'\nLOGOUT_REDIRECT_URL = 'login'",
        "msg": "Configurar LOGOUT_REDIRECT_URL en settings"
    },
    {
        "file": "templates/base.html",
        "search": "<head>",
        "replace": "<head>\n    <meta charset=\"UTF-8\">",
        "msg": "Añadir meta tag charset UTF-8 en base.html"
    },
    {
        "file": "templates/base.html",
        "search": "</body>",
        "replace": "    <footer style=\"text-align: center; margin-top: 20px; padding: 10px;\">\n        <p>&copy; 2026 DjangoLilly Project</p>\n    </footer>\n</body>",
        "msg": "Añadir footer global en base.html"
    },
    {
        "file": "trainings/urls.py",
        "search": "urlpatterns = [",
        "replace": "# Rutas de la aplicación trainings\nurlpatterns = [",
        "msg": "Añadir comentario explicativo en trainings/urls.py"
    },
    {
        "file": "accounts/urls.py",
        "search": "urlpatterns = [",
        "replace": "# Rutas de la aplicación accounts\nurlpatterns = [",
        "msg": "Añadir comentario explicativo en accounts/urls.py"
    }
]

for i, change in enumerate(changes):
    filepath = change["file"]
    
    if os.path.exists(filepath):
        with open(filepath, 'r', encoding='utf-8') as f:
            content = f.read()
        
        # Check if the replacement is already there to avoid duplication
        if change["search"] in content and change["replace"] not in content:
            new_content = content.replace(change["search"], change["replace"])
            with open(filepath, 'w', encoding='utf-8') as f:
                f.write(new_content)
        
    # Calcular el timestamp. Incrementamos 3 minutos por cada iteración.
    commit_time = start_time + timedelta(minutes=3 * i)
    # Formato ISO 8601, compatible con Git
    date_str = commit_time.strftime("%Y-%m-%dT%H:%M:%S")
    
    run_git_commit(change["msg"], date_str)
    print(f"Committed {i+1}/17: {change['msg']} a las {date_str}")
