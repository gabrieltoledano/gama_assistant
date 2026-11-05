import os
import sys
import json
from google.oauth2.credentials import Credentials
from googleapiclient.discovery import build

sys.stdout.reconfigure(encoding='utf-8')

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
TOKEN_PATH = os.path.join(BASE_DIR, 'tokens', 'google_token.json')
RAPA_FOLDER_ID = '1yhIwHJ-2bjkvntIAfWVSaUmsOPsaWdWW'

with open(TOKEN_PATH, 'r', encoding='utf-8') as f:
    token_data = json.load(f)

creds = Credentials(
    token=token_data.get('token'),
    refresh_token=token_data.get('refresh_token'),
    token_uri=token_data.get('token_uri', 'https://oauth2.googleapis.com/token'),
    client_id=token_data.get('client_id'),
    client_secret=token_data.get('client_secret'),
    scopes=token_data.get('scopes')
)

drive = build('drive', 'v3', credentials=creds)

def list_tree(parent_id, prefix=''):
    res = drive.files().list(
        q=f"'{parent_id}' in parents and trashed=false",
        fields='files(id, name, mimeType)',
        orderBy='name'
    ).execute()
    for f in res.get('files', []):
        print(f"{prefix}{f['name']} ({f['mimeType']}) - ID: {f['id']}")
        if f['mimeType'] == 'application/vnd.google-apps.folder':
            list_tree(f['id'], prefix + '  ')

res_oct = drive.files().list(
    q=f"'{RAPA_FOLDER_ID}' in parents and name='2026-10' and trashed=false",
    fields='files(id, name)'
).execute()

oct_id = res_oct['files'][0]['id']
print(f"=== ESTRUCTURA 2026-10 (ID: {oct_id}) ===")
list_tree(oct_id)
