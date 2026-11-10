import os
import json
import sys
from google.oauth2.credentials import Credentials
from google.auth.transport.requests import Request
import gspread
from googleapiclient.discovery import build

try:
    from .config import TOKEN_PATH, CLIENT_SECRET_FILE, TOKENS_DIR
except (ImportError, ValueError):
    from config import TOKEN_PATH, CLIENT_SECRET_FILE, TOKENS_DIR

SCOPES = [
    'https://www.googleapis.com/auth/presentations',
    'https://www.googleapis.com/auth/spreadsheets',
    'https://www.googleapis.com/auth/documents',
    'https://www.googleapis.com/auth/forms',
    'https://www.googleapis.com/auth/drive',
    'https://www.googleapis.com/auth/webmasters',
    'https://www.googleapis.com/auth/webmasters.readonly',
    'https://www.googleapis.com/auth/gmail.modify'
]

def get_google_credentials():
    """
    Obtiene las credenciales OAuth2 personales de usuario.
    Refresca el token automáticamente si expiró el access_token y persiste el nuevo estado.
    """
    if not os.path.exists(TOKEN_PATH):
        raise FileNotFoundError(
            f"No se encontró el token de usuario en '{TOKEN_PATH}'. "
            "Ejecutá 'python .output/Scripts/google_login.py' para autenticar tu cuenta personal."
        )

    with open(TOKEN_PATH, 'r', encoding='utf-8') as f:
        token_data = json.load(f)

    creds = Credentials(
        token=token_data.get('token'),
        refresh_token=token_data.get('refresh_token'),
        token_uri=token_data.get('token_uri', 'https://oauth2.googleapis.com/token'),
        client_id=token_data.get('client_id'),
        client_secret=token_data.get('client_secret'),
        scopes=token_data.get('scopes', SCOPES)
    )

    # Si expiró el access_token puntual (dura 1 hora), refrescarlo con el refresh_token
    if creds.expired and creds.refresh_token:
        try:
            creds.refresh(Request())
            # Actualizar token guardado
            token_data['token'] = creds.token
            with open(TOKEN_PATH, 'w', encoding='utf-8') as f:
                json.dump(token_data, f, indent=2)
        except Exception as e:
            raise RuntimeError(
                f"Error refrescando el token OAuth2: {e}. "
                "Ejecutá 'python .output/Scripts/google_login.py' para reautenticar."
            )

    return creds

def get_gspread_client():
    """Retorna cliente de gspread autorizado con la cuenta de usuario personal."""
    creds = get_google_credentials()
    return gspread.authorize(creds)

def get_drive_service():
    """Retorna cliente de Google Drive API v3."""
    creds = get_google_credentials()
    return build('drive', 'v3', credentials=creds)

def get_slides_service():
    """Retorna cliente de Google Slides API v1."""
    creds = get_google_credentials()
    return build('slides', 'v1', credentials=creds)

def get_docs_service():
    """Retorna cliente de Google Docs API v1."""
    creds = get_google_credentials()
    return build('docs', 'v1', credentials=creds)

def get_gmail_service():
    """Retorna cliente de Gmail API v1."""
    creds = get_google_credentials()
    return build('gmail', 'v1', credentials=creds)

def get_search_console_service():
    """Retorna cliente de Google Search Console (Search Console API v1 / webmasters v3)."""
    creds = get_google_credentials()
    return build('searchconsole', 'v1', credentials=creds)
