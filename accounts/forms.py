from django import forms
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.models import User

class CustomUserCreationForm(UserCreationForm):
    """Formulario de registro de usuario con mensajes de error personalizados y correo obligatorio."""
    
    email = forms.EmailField(
        required=True,
        label="Correo electrónico",
        help_text="Requerido. Ingresa una dirección de correo válida."
    )

    class Meta(UserCreationForm.Meta):
        model = User
        fields = ("username", "email")

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        # Personalizar etiquetas y mensajes de error
        self.fields['username'].label = "Nombre de usuario"
        self.fields['username'].error_messages = {
            'required': '⚠️ Por favor, ingresa un nombre de usuario.',
            'invalid': '⚠️ El nombre de usuario solo puede contener letras, números y los caracteres @/./+/-/_.',
            'unique': '⚠️ Este nombre de usuario ya está registrado en la app.'
        }
        self.fields['email'].error_messages = {
            'required': '⚠️ Por favor, ingresa un correo electrónico.',
            'invalid': '⚠️ Por favor, ingresa una dirección de correo electrónico válida (ej: usuario@dominio.com).'
        }
        
    def clean_email(self):
        email = self.cleaned_data.get('email')
        if User.objects.filter(email=email).exists():
            raise forms.ValidationError("⚠️ Este correo electrónico ya está registrado por otro usuario.")
        return email

    def clean(self):
        cleaned_data = super().clean()
        return cleaned_data
