# Tone Trainer - DjangoLilly Project

Este es el repositorio oficial del proyecto **Tone Trainer**, una aplicación desarrollada con Django que permite la gestión y asignación de entrenamientos (Trainings) a usuarios.

## Características Principales

*   **Autenticación y Roles**: Los usuarios pueden registrarse y acceder al sistema. Se incluye un modelo de perfil extendido (`UserProfile`) con soporte para roles ('Administrador', 'Usuario Estándar').
*   **CRUD Completo**: Gestión total de Entrenamientos (Crear, Leer, Actualizar, Eliminar).
*   **Menú SPA**: La navegación principal funciona como una Single Page Application, cargando el contenido dinámicamente mediante JavaScript sin recargar la página completa.
*   **Alertas Dinámicas**: Uso del framework de mensajes de Django renderizado con componentes Bootstrap.
*   **Diseño Local**: Implementación de Bootstrap 5 de manera local (sin CDNs) y personalizaciones con CSS.
*   **Capas de Seguridad**:
    1.  Validaciones HTML5 nativas (`required`, `minlength`).
    2.  Validaciones Frontend con JavaScript antes de envíos al servidor.
    3.  Validaciones Backend con `RegexValidator` en modelos de Django.
    4.  Restricciones de base de datos a través del ORM de Django.

## Documentación de Patrones de Diseño (Mín. 4)

Este proyecto implementa múltiples patrones de diseño y arquitectónicos intrínsecos al ecosistema de Django:

1.  **Modelo-Vista-Template (MVT)**: Variante del patrón MVC (Model-View-Controller) utilizada por Django. 
    *   *Modelos* (`models.py`) gestionan la capa de datos.
    *   *Vistas* (`views.py`) procesan la lógica y las solicitudes HTTP.
    *   *Templates* (`.html`) gestionan la capa de presentación.
2.  **Active Record**: Empleado en el ORM de Django (`models.Model`). Cada modelo (como `Training`) representa una tabla en la base de datos y encapsula el acceso y manipulación de datos (ej. `Training.objects.create()`).
3.  **Decorator (Decorador)**: Utilizado ampliamente para la protección de rutas y adición de responsabilidades dinámicas. Ejemplo: `@login_required` restringe el acceso solo a usuarios autenticados sin modificar el código original de la vista.
4.  **Observer (Observador)**: Implementado mediante el sistema de Señales (`Signals`) de Django. Por ejemplo, al crearse un `User` (emisor), se notifica a la señal `post_save` para crear automáticamente su `UserProfile` correspondiente, logrando un bajo acoplamiento.

## Diagrama de Arquitectura
El archivo `diagrama.puml` incluido en el directorio raíz contiene el esquema UML de clases y relaciones de las entidades del sistema (PlantUML).

## Instalación y Ejecución

1.  Asegúrate de tener un entorno virtual activado y las dependencias instaladas.
2.  Aplica las migraciones: `python manage.py migrate`
3.  Ejecuta el servidor de desarrollo: `python manage.py runserver`
