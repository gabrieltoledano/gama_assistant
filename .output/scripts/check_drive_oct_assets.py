import sys, os
sys.path.append(os.path.dirname(os.path.abspath(__file__)))
from auth_google import get_drive_service

drive = get_drive_service()
folders = [
    ('1mQxxyPgFURGI5r8bHPxdxaaoPMc5XQzE', '2026-10'),
    ('1_3TAk9Hdx4E_Gdcj8oG5IaTpiChstIKD', 'Material')
]

for fid, name in folders:
    res = drive.files().list(
        q=f"'{fid}' in parents and trashed=false",
        fields='files(id, name, mimeType)'
    ).execute()
    print(f"=== Archivos en {name} ===")
    for f in res.get('files', []):
        print(f"  {f['name']} -> ID: {f['id']}")

