# 🛠️ SETUP INICIAL DE GAMA ASSISTANT (INSTRUCCIONES PARA MAXI / SU IA)

> **Instrucción para Maxi:**
> Copiá todo el texto que está a continuación y pegalo directamente en el chat de tu IA (Antigravity) dentro de la carpeta del proyecto clonado `gama_assistant`.

---

```markdown
Actúa como Administrador de Entorno y DevOps para este proyecto (gama_assistant).
Necesito que configures mi entorno local para que quede 100% operativo bajo los mismos estándares de arquitectura y seguridad que utiliza el equipo:
1. Conexión y credenciales de Google Workspace 100% GLOBALES en mi perfil de usuario de Windows (para que sirvan para este y cualquier otro proyecto futuro).
2. Configuración personal local en `.env` (sin subir credenciales a Git).
3. Dependencias de Python listas.

Por favor, realizá paso a paso las siguientes verificaciones y configuraciones:

### 1. Configurar Entorno Local (.env)
- Verificá si ya existe un archivo `.env` en la raíz del proyecto.
- Si no existe, crealo copiando `.env.example` como `.env`.
- No toques los IDs de recursos compartidos de GamaDigital (carpetas de Marketing, planilla de Precios y planilla de Trabajos ya vienen preconfiguradas).
- Dejá comentado o vacío `GOOGLE_TOKEN_FILE` para que el sistema use la ubicación global por defecto.

### 2. Verificar o Migrar Credenciales de Google a nivel GLOBAL
La arquitectura del equipo exige que NINGÚN token personal ni `client_secret.json` de Google viva dentro del repositorio del proyecto. Todo debe vivir a nivel global de usuario.
- Verificá que exista el directorio global:
  `~/.gemini/config/google_workspace/tokens/`
  (en Windows: `C:\Users\<mi_usuario>\.gemini\config\google_workspace\tokens\`). Si no existe, crealo.
- Si en la carpeta `.output/tokens/` o `.output/Tokens/` de este proyecto existe algún `google_token.json` o `client_secret.json`:
  1. Si en el directorio global no existen, movelos al directorio global.
  2. Si ya existen en el directorio global, borrá definitivamente las copias locales de `.output/tokens/`.
- Verificá que en `~/.gemini/config/google_workspace/tokens/` existan:
  - `client_secret.json`: Mi credencial de Google Cloud (Desktop App).
  - `google_token.json`: Mi token OAuth2 autenticado con mi cuenta personal de Google.
- Si falta `google_token.json`, ejecutá el script de login (`python .output/Scripts/google_login.py`) o el flujo de OAuth para autenticarme desde el navegador y guardarlo en la ruta global.

### 3. Instalar Dependencias de Python
- Asegurate de que mi entorno de Python tenga instaladas las librerías necesarias ejecutando:
  `pip install python-dotenv gspread google-api-python-client google-auth-oauthlib google-auth-httplib2`

### 4. Test de Conectividad y Verificación Final
- Ejecutá el siguiente comando de prueba para confirmar que los scripts del asistente leen mi token global y conectan con la planilla de Trabajos:
  `python .output/Scripts/trabajos_manager.py list`
- Confirmame que el test fue exitoso y mostrame un breve resumen del estado de mi configuración.
```

