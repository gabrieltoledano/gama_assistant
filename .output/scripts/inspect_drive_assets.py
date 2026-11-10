import os, json
from google.oauth2.credentials import Credentials
from googleapiclient.discovery import build

creds = Credentials.from_authorized_user_file('.output/Tokens/google_token.json')
drive = build('drive', 'v3', credentials=creds)
slides_service = build('slides', 'v1', credentials=creds)

parent_id = '1zmFfxQWxzx2HhoW8otCoq8UKZl1ciQKW' # Carpeta RAPA 2026-09
res = drive.files().list(q=f"'{parent_id}' in parents and trashed=false", fields='files(id, name, mimeType)').execute()

print("--- ESTRUCTURA EN DRIVE ---")
for f in res.get('files', []):
    if f['mimeType'] == 'application/vnd.google-apps.folder':
        print(f"CARPETA: {f['name']} (ID: {f['id']})")
        sub_res = drive.files().list(q=f"'{f['id']}' in parents and trashed=false", fields='files(id, name, mimeType)').execute()
        for sf in sub_res.get('files', []):
            print(f"   SUB: {sf['name']} (ID: {sf['id']}) - {sf['mimeType']}")
            if sf['mimeType'] == 'application/vnd.google-apps.folder':
                ver_files = drive.files().list(q=f"'{sf['id']}' in parents and trashed=false", fields='files(id, name, mimeType, webContentLink)').execute()
                for vf in ver_files.get('files', []):
                    print(f"      FILE: {vf['name']} (ID: {vf['id']})")
