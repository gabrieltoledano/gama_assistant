# Guía de Autenticación de Google Workspace (OAuth Personal)

Este proyecto opera exclusivamente mediante **credenciales personales de usuario (OAuth 2.0)**, permitiendo acceso nativo a Google Drive, Slides, Docs y Sheets con los permisos reales de la cuenta de Google de cada miembro del equipo (sin depender de Cuentas de Servicio).

---

## 🚀 Cómo configurar tu cuenta (Para vos o Maxi)

### 1. Obtener credenciales de Google Cloud
1. Entrar a [Google Cloud Console](https://console.cloud.google.com/).
2. Ir a **Pantalla de consentimiento de OAuth** (*OAuth consent screen*):
   - En **Público / Estado de publicación**, asegurarse de que esté en **"En producción"** (o *"Publicar app"*). Esto garantiza que el token tenga **duración indefinida** y no expire cada 7 días.
3. Ir a **Credenciales** (*Credentials*) -> **Crear credenciales** -> **ID de cliente de OAuth**:
   - **Tipo de aplicación:** `App de escritorio` (*Desktop App*).
   - Nombre: `Gama Assistant Local`.
4. Descargar el archivo JSON resultante.

### 2. Ubicar el archivo en el proyecto
Renombrar el archivo descargado y guardarlo en:
```text
.output/tokens/client_secret.json
```
*(Esta carpeta está protegida e ignorada por Git, por lo que tus credenciales nunca se subirán al repositorio).*

### 3. Generar el Token de Acceso
Ejecutar desde la terminal:
```bash
python .output/scripts/google_login.py
```
- Se abrirá la pantalla de login en el navegador.
- Iniciar sesión con tu cuenta de Google.
- Aceptar los permisos (si Google muestra advertencia de app no verificada, hacer clic en *Avanzado* -> *Ir a la aplicación*).
- Listo: se creará automáticamente `.output/tokens/google_token.json`.

---

## 🛠️ Uso en Scripts de Python

Todos los scripts deben importar directamente las conexiones desde el módulo centralizado:

```python
from auth_google import get_gspread_client, get_drive_service, get_slides_service

# Google Sheets
gc = get_gspread_client()
sh = gc.open_by_key("ID_DEL_SHEET")

# Google Drive API v3
drive = get_drive_service()

# Google Slides API v1
slides = get_slides_service()
```

El módulo [`auth_google.py`](file:///w:/gama_assistant/.output/scripts/auth_google.py) se encarga de refrescar el token de acceso automáticamente en segundo plano cuando sea necesario, sin requerir reautenticación manual.
