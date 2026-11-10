import sys
import os

sys.stdout.reconfigure(encoding='utf-8')
sys.path.append(os.path.abspath('.'))
sys.path.append(os.path.abspath('.output/Scripts'))

from auth_google import get_drive_service

drive = get_drive_service()

# 1. Ver qué contiene la carpeta 2026-09
sep_folder_id = '1zmFfxQWxzx2HhoW8otCoq8UKZl1ciQKW'
print(f"=== Contenido de 2026-09 ({sep_folder_id}) ===")
res = drive.files().list(
    q=f"'{sep_folder_id}' in parents and trashed = false",
    fields="files(id, name, mimeType)"
).execute()
for f in res.get('files', []):
    print(f"  {f.get('name')} ({f.get('mimeType')}) -> ID: {f.get('id')}")

# 2. Ver detalles del reporte de Septiembre
rep_sep_id = '10BiiEPQii2AJcyubvye6FhL0fEkfI3PQsPoj6YwcL8o'
f = drive.files().get(fileId=rep_sep_id, fields="id, name, mimeType, parents").execute()
print(f"\nReporte Septiembre: {f.get('name')} | Parents: {f.get('parents')}")

