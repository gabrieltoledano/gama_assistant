# 📘 Instructivo de Setup para Maxi: Conexión con Cuenta Personal de Google

Este documento explica cómo configurar tu propia cuenta de Google en este proyecto para tener acceso irrestricto y permanente a Google Drive, Sheets y Slides sin depender de cuentas de servicio ni tener que renovar tokens cada 7 días.

---

## 📌 Paso 1: Configurar tu App en Google Cloud Console (Una sola vez)

1. Ingresá a [Google Cloud Console](https://console.cloud.google.com/) con tu cuenta de Google.
2. Creá un proyecto nuevo (o seleccioná uno existente si ya tenés).
3. **Habilitar las APIs necesarias:**
   - En el buscador superior, buscá y dale **"Habilitar"** a cada una:
     - `Google Drive API`
     - `Google Sheets API`
     - `Google Slides API`
     - `Google Docs API`
4. **Configurar la Pantalla de Consentimiento (OAuth):**
   - Andá a **APIs y servicios** > **Pantalla de consentimiento de OAuth** (o **Google Auth Platform**).
   - Tipo de usuario: Seleccioná **Externo**.
   - En **Información de la marca**:
     - Nombre de la app: `Gama Assistant` (o lo que quieras).
     - Correo de soporte: Tu email.
     - Email de contacto del desarrollador: Tu email.
     - *(El resto de los campos de links podés dejarlos vacíos)*. Guardar.
   - En **Público / Estado de publicación**:
     - Hacé clic en **"PUBLICAR APP"** (o confirmá para pasarla de *Prueba* a *En producción*).
     - ⚠️ **Nota clave:** Esto es lo que evita que el token expire a los 7 días. Si te sale advertencia de verificación de Google, no le des importancia; para uso personal funciona directo.
5. **Crear las Credenciales OAuth:**
   - Andá a **APIs y servicios** > **Credenciales**.
   - Clic en **+ Crear credenciales** > **ID de cliente de OAuth**.
   - Tipo de aplicación: Seleccioná **"App de escritorio"** (*Desktop App*).
   - Nombre: `Gama Assistant Local`.
   - Clic en **Crear**.
   - En la ventana que aparece, hacé clic en **"Descargar JSON"**.

---

## 📌 Paso 2: Ubicar tus credenciales y configurar el `.env`

1. En la raíz de tu proyecto clonado, si no existe el archivo `.env`, crealo copiando `.env.example`:
   ```bash
   cp .env.example .env
   ```
2. Si no existe la carpeta `.output/tokens/`, creala.
3. Renombrá el archivo JSON que descargaste a `client_secret.json` y pegalo en:
   ```text
   .output/tokens/client_secret.json
   ```
   *(Esta carpeta y el archivo `.env` están ignorados por `.gitignore`, por lo que tus credenciales nunca se subirán a Git).*
4. **Configuración opcional en `.env`:**
   El proyecto ya incluye un módulo [`config.py`](file:///.output/scripts/config.py) que detecta automáticamente las rutas relativas en cualquier computadora o disco donde clones el proyecto.
   Si querés personalizar la ubicación de tokens o cambiar los IDs de Google Drive/Sheets, podés hacerlo agregando variables en tu `.env`:
   - `GOOGLE_TOKENS_DIR`: Ruta personalizada para los tokens (por defecto usa `.output/tokens/`).
   - `GOOGLE_DRIVE_MARKETING_ROOT_ID`: ID de la carpeta raíz de Marketing en Google Drive.
   - `GOOGLE_SHEET_PRECIOS_ID`: ID de la planilla oficial de precios.

---

## 📌 Paso 3: Iniciar Sesión (Generar tu Token)

1. Abrí una terminal en la raíz del proyecto.
2. Ejecutá:
   ```bash
   python .output/scripts/google_login.py
   ```
3. Se va a abrir automáticamente tu navegador:
   - Seleccioná tu cuenta de Google.
   - Si Google muestra la pantalla *"Google no verificó esta app"*, hacé clic en **"Configuración avanzada"** (o *Advanced*) y luego en **"Ir a Gama Assistant (no seguro)"**.
   - Hacé clic en **"Continuar"** / **"Permitir todo"**.
4. Vas a ver una pantalla con tilde verde que dice *"¡Conectado con éxito!"*. Ya podés cerrar la pestaña.

---

## 📌 Paso 4: Validar que todo funciona

Para comprobar que tus credenciales tienen acceso pleno a tus recursos, corré en la terminal:

```bash
python -c "
import sys; sys.path.append(r'.output\scripts')
from auth_google import get_drive_service, get_gspread_client
drive = get_drive_service()
print('Drive Conectado:', drive.about().get(fields='user').execute()['user']['emailAddress'])
"
```

Si imprime tu correo electrónico, **ya estás listo**. El token se refrescará automáticamente en segundo plano cada vez que lo uses y no te va a volver a pedir login semanal.

---

## 📌 Paso 5 (Opcional): Activar Servidor MCP en tu IDE

Si querés que Antigravity tenga las herramientas de Google integradas como herramientas nativas de chat (MCP):
1. Abrí `C:\Users\<tu-usuario>\.gemini\config\mcp_config.json`.
2. Agregá el servidor `google-workspace`:
   ```json
   {
     "mcpServers": {
       "google-workspace": {
         "command": "python",
         "args": [
           "w:/gama_assistant/.output/scripts/google_workspace_mcp.py"
         ]
       }
     }
   }
   ```
Al reiniciar Antigravity, la IA dispondrá de llamadas directas para leer/escribir celdas de Sheets, listar Drive y consultar presentaciones sin requerir scripts intermedios.
