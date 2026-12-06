# Configuración de SMTP con Gmail

Esta guía explica cómo configurar el envío de correos electrónicos usando el servidor SMTP nativo de Gmail en el proyecto VEXOR GAMING.

## Backend utilizado

Se utiliza el backend SMTP nativo de Django:

```python
EMAIL_BACKEND = 'django.core.mail.backends.smtp.EmailBackend'
```

## Variables de entorno

Agrega las siguientes variables en tu archivo `.env`:

| Variable | Valor ejemplo | Descripción |
|----------|---------------|-------------|
| `EMAIL_BACKEND` | `django.core.mail.backends.smtp.EmailBackend` | Backend de correo de Django |
| `EMAIL_HOST` | `smtp.gmail.com` | Servidor SMTP de Gmail |
| `EMAIL_PORT` | `587` | Puerto SMTP (TLS) |
| `EMAIL_USE_TLS` | `True` | Habilitar TLS |
| `EMAIL_HOST_USER` | `tu-correo@gmail.com` | Tu dirección de Gmail |
| `EMAIL_HOST_PASSWORD` | `tu-app-password` | Contraseña de aplicación de Gmail |
| `DEFAULT_FROM_EMAIL` | `VEXOR GAMING <noreply@vexor-gaming.com>` | Remitente por defecto |

## Obtener una contraseña de aplicación (App Password)

Gmail ya no permite el uso de tu contraseña normal para apps externas si tienes activada la verificación en dos pasos. Debes generar una **App Password**:

1. Ve a tu [Cuenta de Google](https://myaccount.google.com/).
2. Accede a **Seguridad** > **Verificación en dos pasos** (actívala si no está activa).
3. Busca **Contraseñas de aplicaciones** y crea una para "Correo".
4. Copia la contraseña de 16 caracteres generada.
5. Pégala en `EMAIL_HOST_PASSWORD` de tu `.env`.

> ⚠️ Nunca subas tu contraseña real de Gmail al repositorio. El archivo `.env` está en `.gitignore`.

## Archivo `.env` completo (ejemplo)

```ini
# Email SMTP nativo con Gmail
EMAIL_BACKEND=django.core.mail.backends.smtp.EmailBackend
EMAIL_HOST=smtp.gmail.com
EMAIL_PORT=587
EMAIL_USE_TLS=True
EMAIL_HOST_USER=tu-correo@gmail.com
EMAIL_HOST_PASSWORD=tu-app-password-de-gmail
DEFAULT_FROM_EMAIL=VEXOR GAMING <noreply@vexor-gaming.com>
```

## Probar el envío de correo

Desde la shell de Django:

```bash
python manage.py shell
```

```python
from django.core.mail import send_mail

send_mail(
    'Prueba de SMTP',
    'Este es un correo de prueba enviado desde VEXOR GAMING.',
    'tu-correo@gmail.com',
    ['destinatario@example.com'],
    fail_silently=False,
)
```

Si todo está configurado correctamente, recibirás el correo en la bandeja de entrada del destinatario.

## Notas

- Gmail tiene límites de envío diario (unos 500 correos para cuentas gratuitas).
- Si usas 2FA en tu cuenta de Google, la contraseña de aplicación es obligatoria.
- En desarrollo, si prefieres no enviar correos reales, puedes volver al backend de consola:

  ```ini
  EMAIL_BACKEND=django.core.mail.backends.console.EmailBackend
  ```

  Esto imprimirá los correos por consola en lugar de enviarlos.
