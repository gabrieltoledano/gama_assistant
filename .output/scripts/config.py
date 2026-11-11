import os
from pathlib import Path

# Cargar .env de la raíz si python-dotenv está disponible
try:
    from dotenv import load_dotenv
    # Buscar el .env en la raíz del proyecto (2 niveles arriba de .output/Scripts)
    _root_env = Path(__file__).resolve().parent.parent.parent / '.env'
    if _root_env.exists():
        load_dotenv(dotenv_path=_root_env)
    else:
        load_dotenv()
except ImportError:
    pass

# Directorios base dinámicos (calculados a partir de la ubicación de este archivo)
SCRIPTS_DIR = Path(__file__).resolve().parent
OUTPUT_DIR = SCRIPTS_DIR.parent
PROJECT_ROOT = OUTPUT_DIR.parent

# Tokens y credenciales de Google Workspace
# Prioridad 1: Ubicación GLOBAL en el perfil de usuario (~/.gemini/config/google_workspace/tokens)
# Prioridad 2: Variable de entorno GOOGLE_TOKEN_FILE o GOOGLE_TOKENS_DIR si se especifica en .env
# Prioridad 3: Fallback local en .output/tokens si existiera
GLOBAL_TOKENS_DIR = Path.home() / '.gemini' / 'config' / 'google_workspace' / 'tokens'

_custom_token_file = os.getenv('GOOGLE_TOKEN_FILE')
if _custom_token_file:
    _custom_path = Path(_custom_token_file)
    TOKEN_PATH = _custom_path if _custom_path.is_absolute() else (PROJECT_ROOT / _custom_path)
    TOKENS_DIR = TOKEN_PATH.parent
elif (GLOBAL_TOKENS_DIR / 'google_token.json').exists():
    TOKENS_DIR = GLOBAL_TOKENS_DIR
    TOKEN_PATH = GLOBAL_TOKENS_DIR / 'google_token.json'
else:
    TOKENS_DIR = Path(os.getenv('GOOGLE_TOKENS_DIR', str(OUTPUT_DIR / 'tokens')))
    TOKEN_PATH = TOKENS_DIR / 'google_token.json'

CLIENT_SECRET_PATH = TOKENS_DIR / 'client_secret.json'
DOCS_SECRET_PATH = OUTPUT_DIR / 'docs' / 'client_secret_1074799421235-cav0ekefrhsejgf655ft5u0ebu2e019q.apps.googleusercontent.com.json'

CLIENT_SECRET_FILE = CLIENT_SECRET_PATH if CLIENT_SECRET_PATH.exists() else (DOCS_SECRET_PATH if DOCS_SECRET_PATH.exists() else (GLOBAL_TOKENS_DIR / 'client_secret.json'))

# IDs de Google Workspace configurables vía .env con valores por defecto
GOOGLE_DRIVE_MARKETING_ROOT_ID = os.getenv('GOOGLE_DRIVE_MARKETING_ROOT_ID', '18mFyF3Kr30zyeZyd-fYTpd4NiOlMLMqH')
GOOGLE_SHEET_PRECIOS_ID = os.getenv('GOOGLE_SHEET_PRECIOS_ID', '1mJhbFBTfvyLC5PAjvZxf8FR1m1Hj1PBxPOfVSQMlH8s')

