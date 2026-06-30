# 🎯 Tone Trainer — DjangoLilly Project
**Autor:** [Juansin-vv](https://github.com/Juansin-vv) · **Repositorio:** [Juansin-vv/Django_lilly](https://github.com/Juansin-vv/Django_lilly)

¡Bienvenido al repositorio oficial del proyecto **Tone Trainer**! Esta es una aplicación web robusta, modular y responsiva desarrollada con el framework web **Django 6.0**, diseñada específicamente para la administración, control y asignación dinámica de entrenamientos de entrenamiento a usuarios.

El sistema destaca por incorporar una navegación interactiva fluida basada en el patrón de arquitectura **SPA (Single Page Application)** escrita en JavaScript puro, combinando altos estándares de seguridad backend con una experiencia de usuario sumamente pulida.

---

## 🛠️ Arquitectura del Proyecto y Estructura

El proyecto se divide en aplicaciones Django limpiamente desacopladas para mantener el principio de responsabilidad única:

*   **`core/`**: Configuración general del proyecto, enrutamiento raíz de URLs y configuraciones globales del entorno (`settings.py`).
*   **`accounts/`**: Gestión de usuarios, perfiles de usuario extendidos (`UserProfile`), roles (Administrador y Estándar), lógica de registro e inicio de sesión.
*   **`trainings/`**: Lógica de negocio para la gestión completa del ciclo de vida de los entrenamientos (CRUD) y control de asignaciones.
*   **`static/`**: Recursos locales estáticos de estilos CSS y scripts JavaScript, garantizando que el aplicativo sea 100% independiente de conexiones externas.
*   **`templates/`**: Capa de presentación estructurada basada en herencia de templates con un diseño visual moderno y responsivo.

---

## 🚀 Características y Módulos Principales

### 1. Control de Acceso Basado en Roles (RBAC)
*   **Roles del Sistema**: Administrador (`admin`) y Usuario Estándar (`user`).
*   **Registro Obligatorio con Correo**: El formulario de registro obliga a ingresar una dirección de correo válida. La unicidad del correo está garantizada en base de datos.
*   **Restricciones de Interfaz**: Los usuarios estándar solo pueden visualizar los entrenamientos asignados en modo lectura. Solo los administradores pueden crear, modificar o eliminar registros y gestionar el catálogo de usuarios del sistema.

### 2. CRUD Completo con Paginación Optimizada
*   **Control del Ciclo de Vida**: Formularios de creación, lectura detallada, actualización y borrado con confirmación de seguridad para entrenamientos (`Training`).
*   **Paginación Fluida**: Tanto la lista de entrenamientos como la tabla de usuarios del panel de administración están paginadas a **10 elementos por página** en el servidor, incorporando un paginador interactivo en el frontend para evitar sobrecargas de rendimiento.

### 3. Navegación Single Page Application (SPA)
*   La barra de navegación permite interactuar entre vistas sin realizar recargas completas de página. Mediante peticiones asíncronas (`fetch()`), el navegador reemplaza únicamente el nodo `#spa-content` y actualiza la barra de direcciones con la API `history.pushState()`, manteniendo la velocidad de carga al mínimo.

### 4. Sistema de Alertas Contextuales
*   Integración del framework de mensajes de Django (`django.contrib.messages`) con alertas estilizadas de Bootstrap. Muestra alertas informativas con colores representativos (verde para éxitos, rojo para errores críticos, azul para información de sistema).

### 5. Interfaz de Usuario de Alto Nivel
*   **Bootstrap 5 Local**: Dependencias de CSS y JS almacenadas localmente para permitir el funcionamiento sin internet (cero CDNs).
*   **Tema Claro/Oscuro Persistente**: Switch de tema en cabecera que se persiste automáticamente en el dispositivo a través de `localStorage`.

---

## 🔒 Modelo de Seguridad de 4 Capas

El aplicativo está blindado mediante un flujo de validaciones y controles en cascada:

```
[ Capa 1: HTML5 ] ──> [ Capa 2: JS Frontend ] ──> [ Capa 3: Regex backend ] ──> [ Capa 4: ORM DB ]
```

1.  **Capa 1 (HTML5 nativo)**: Los campos de entrada de datos incorporan atributos restrictivos como `required`, `minlength="3"`, e `inputs` específicos (como `type="email"`).
2.  **Capa 2 (JavaScript Frontend)**: Los formularios tienen desactivados los popups nativos molestos del navegador (`novalidate`) y realizan validaciones por código JS. Si falta el signo `@` en el correo o si la longitud del título del entrenamiento es muy corta, inyecta alertas estilizadas con el diseño nativo de la app antes de mandar datos al servidor.
3.  **Capa 3 (Regex Backend)**: A nivel de servidor, el modelo `Training` valida el campo de título mediante un `RegexValidator` para asegurar que comience con un carácter alfanumérico y carezca de inyecciones de caracteres extraños.
4.  **Capa 4 (Base de Datos / ORM)**: Integridad referencial mediante llaves foráneas con eliminaciones en cascada (`on_delete=models.CASCADE`), tipos de datos explícitos (`IntegerField`, `DateField`) y limitación por elecciones estrictas (`choices`) para roles y estados.

---

## 🎨 Patrones de Diseño e Ingeniería de Software

Este desarrollo documenta e implementa 4 patrones de diseño fundamentales:

1.  **Modelo-Vista-Template (MVT)**: Variante del patrón arquitectónico MVC nativo de Django. Desacopla los datos (`models.py`), el procesamiento de peticiones y control de flujo (`views.py`), y la maquetación visual (`templates/`).
2.  **Active Record**: Empleado nativamente en el ORM de Django. Cada clase de modelo representa una tabla en la base de datos y cada instancia es un registro, encapsulando directamente las operaciones de guardado y lectura de datos (ej: `Training.objects.create()`).
3.  **Decorator (Decorador)**: Usado para inyectar comportamientos y restricciones de seguridad en las vistas de forma dinámica sin modificar el código original (ej: `@login_required` para exigir inicio de sesión).
4.  **Observer (Observador)**: Implementado mediante el sistema de señales de Django (`Signals`). Al crearse una instancia de `User`, el emisor notifica a la señal `post_save` (el observador) para instanciar automáticamente su perfil `UserProfile` correspondiente.

---

## 📊 Modelado del Sistema y Diagramas UML

Los diagramas UML del proyecto se encuentran en el directorio raíz en formato PlantUML. Para visualizarlos, pega el contenido de cada archivo en [https://www.plantuml.com/plantuml/uml/](https://www.plantuml.com/plantuml/uml/):

*   **`diagrama_estructura.puml`** *(nuevo)*: Diagrama de componentes que muestra la estructura completa del proyecto: todas las apps, archivos, sus roles en la arquitectura MVT y las relaciones entre capas.
*   **`diagrama_clases.puml`**: Representa el diagrama de clases del dominio, mostrando los campos de los modelos `User`, `UserProfile`, `Training` y sus multiplicidades (1 a 1 y 1 a muchos).
*   **`diagrama_casos_uso.puml`**: Muestra las interacciones y permisos de los actores (Usuario Anónimo, Usuario Estándar y Administrador) con el software.
*   **`diagrama_secuencia.puml`**: Ilustra el ciclo de vida de una petición HTTP/Fetch asíncrona a través del router, el mixin de seguridad, la vista de control y la base de datos.

---

## 🛠️ Instalación y Ejecución Local

Sigue estos pasos para levantar la aplicación en tu entorno de desarrollo local:

### 1. Clonar el repositorio y acceder
```bash
git clone https://github.com/Juansin-vv/Django_lilly.git
cd Django_lilly
```

### 2. Configurar el Entorno Virtual
En Windows:
```powershell
python -m venv venv
.\venv\Scripts\activate
```
En macOS/Linux:
```bash
python3 -m venv venv
source venv/bin/activate
```

### 3. Instalar Dependencias
```bash
pip install -r requirements.txt
```
*(Nota: Si no cuentas con un archivo requirements.txt, el proyecto solo requiere `django` instalado en el entorno virtual).*

### 4. Ejecutar Migraciones de Base de Datos
```bash
python manage.py migrate
```

### 5. Sembrar la Base de Datos (Opcional)
Si existe un script de semilla `seed.py`, ejecútalo para cargar datos iniciales:
```bash
python seed.py
```

### 6. Iniciar Servidor de Desarrollo
```bash
python manage.py runserver
```
Accede a la aplicación desde tu navegador en: [http://127.0.0.1:8000/](http://127.0.0.1:8000/)
