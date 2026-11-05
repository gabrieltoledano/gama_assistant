import sys
import os

sys.stdout.reconfigure(encoding='utf-8')
sys.path.append(os.path.abspath('.'))

from output.scripts.auth_google import get_drive_service

drive = get_drive_service()
folder_id = '1mQxxyPgFURGI5r8bHPxdxaaoPMc5XQzE'  # Octubre 2026

results = drive.files().list(
    q=f"'{folder_id}' in parents and trashed = false",
    fields='files(id, name, mimeType)'
).execute()

for f in results.get('files', []):
    print(f"{f['name']} ({f['mimeType']}) - ID: {f['id']}")

