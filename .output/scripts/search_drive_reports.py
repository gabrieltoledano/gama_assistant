import sys, os
sys.path.append(os.path.dirname(os.path.abspath(__file__)))
from auth_google import get_drive_service

drive = get_drive_service()
res = drive.files().list(
    q="(name contains '.csv' or name contains 'Público' or name contains 'Publico' or name contains 'Octubre' or name contains 'Reporte') and trashed=false",
    fields='files(id, name, modifiedTime, parents)'
).execute()

for f in res.get('files', []):
    print(f"{f['name']} -> ID: {f['id']} (Mod: {f.get('modifiedTime')})")

