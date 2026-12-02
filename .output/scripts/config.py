import os
import re
from pathlib import Path

# Directorios base dinámicos (calculados a partir de la ubicación de este archivo)
SCRIPTS_DIR = Path(__file__).resolve().parent
OUTPUT_DIR = SCRIPTS_DIR.parent
PROJECT_ROOT = OUTPUT_DIR.parent
CLIENTES_DIR = OUTPUT_DIR / 'Clientes'


def _load_env_file(env_path: Path):
    """Carga variables desde un archivo .env sin depender obligatoriamente de python-dotenv."""
    if not env_path.exists():
        return
    try:
        from dotenv import load_dotenv
        load_dotenv(dotenv_path=env_path)
        return
    except ImportError:
        pass

    with open(env_path, 'r', encoding='utf-8') as f:
        for raw_line in f:
            line = raw_line.strip()
            if not line or line.startswith('#') or '=' not in line:
                continue
            key, val = line.split('=', 1)
            key = key.strip()
            val = val.strip().strip('"').strip("'")
            if key and key not in os.environ:
                os.environ[key] = val


_load_env_file(PROJECT_ROOT / '.env')

# Tokens y credenciales de Google Workspace
# Prioridad 1: Variable de entorno GOOGLE_TOKEN_FILE si se especifica en .env
# Prioridad 2: Ubicación GLOBAL en el perfil de usuario (~/.gemini/config/google_workspace/tokens)
# Prioridad 3: Fallback local en .output/Tokens si existiera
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
    TOKENS_DIR = Path(os.getenv('GOOGLE_TOKENS_DIR', str(OUTPUT_DIR / 'Tokens')))
    TOKEN_PATH = TOKENS_DIR / 'google_token.json'


def _find_client_secret() -> Path:
    candidates = [
        TOKENS_DIR / 'client_secret.json',
        GLOBAL_TOKENS_DIR / 'client_secret.json',
    ]
    for c in candidates:
        if c.exists():
            return c
    for search_dir in (TOKENS_DIR, GLOBAL_TOKENS_DIR, OUTPUT_DIR / 'Docs'):
        if search_dir.exists():
            matches = sorted(search_dir.glob('client_secret*.json'))
            if matches:
                return matches[0]
    return GLOBAL_TOKENS_DIR / 'client_secret.json'


CLIENT_SECRET_FILE = _find_client_secret()

# IDs globales de Google Workspace (definidos en .env)
GOOGLE_DRIVE_MARKETING_ROOT_ID = os.getenv('GOOGLE_DRIVE_MARKETING_ROOT_ID', '')
GOOGLE_SHEET_PRECIOS_ID = os.getenv('GOOGLE_SHEET_PRECIOS_ID', '')
GOOGLE_SHEET_TRABAJOS_ID = os.getenv('GOOGLE_SHEET_TRABAJOS_ID', '')


def load_client_profile(client_name: str) -> dict:
    """
    Lee .output/Clientes/{client_name}.md y extrae IDs compartidos del cliente
    (Spreadsheet ID, Carpeta de Períodos en Drive, etc.).
    """
    profile_path = CLIENTES_DIR / f'{client_name}.md'
    if not profile_path.exists():
        raise FileNotFoundError(f"No se encontró el perfil del cliente en: {profile_path}")

    content = profile_path.read_text(encoding='utf-8')
    data = {'profile_path': str(profile_path)}

    m_sheet = re.search(r'spreadsheets/d/([a-zA-Z0-9_-]+)', content)
    if m_sheet:
        data['spreadsheet_id'] = m_sheet.group(1)

    m_drive = re.search(r'Carpeta de Períodos en Google Drive:.*?`ID:\s*([a-zA-Z0-9_-]+)`', content)
    if m_drive:
        data['drive_folder_id'] = m_drive.group(1)

    m_inf = re.search(r'Carpeta de Informes Mensuales:.*?`ID:\s*([a-zA-Z0-9_-]+)`', content)
    if m_inf:
        data['informes_folder_id'] = m_inf.group(1)

    return data
