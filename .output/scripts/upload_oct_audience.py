import sys
import os
import mimetypes
from googleapiclient.http import MediaFileUpload

sys.stdout.reconfigure(encoding='utf-8')
sys.path.append(os.path.abspath('.'))
sys.path.append(os.path.abspath('.output/Scripts'))

from auth_google import get_drive_service

drive = get_drive_service()
oct_folder = '1mQxxyPgFURGI5r8bHPxdxaaoPMc5XQzE'

def upload_or_update(local_path, file_name):
    # Buscar si ya existe
    res = drive.files().list(
        q=f"'{oct_folder}' in parents and name = '{file_name}' and trashed = false",
        fields="files(id, name)"
    ).execute()
    files = res.get('files', [])
    
    media = MediaFileUpload(local_path, mimetype='image/png')
    if files:
        file_id = files[0]['id']
        drive.files().update(fileId=file_id, media_body=media).execute()
        print(f"Actualizado {file_name} -> ID: {file_id}")
    else:
        body = {'name': file_name, 'parents': [oct_folder]}
        f = drive.files().create(body=body, media_body=media, fields='id').execute()
        file_id = f.get('id')
        print(f"Creado {file_name} -> ID: {file_id}")
    
    # Permiso público
    try:
        drive.permissions().create(fileId=file_id, body={'role': 'reader', 'type': 'anyone'}).execute()
    except:
        pass
    return file_id

fb_id = upload_or_update('w:/gama_assistant/.output/Marketing/Rapa/assets/2026-10/Publico_Facebook.png', 'Público_Octubre_Facebook.png')
ig_id = upload_or_update('w:/gama_assistant/.output/Marketing/Rapa/assets/2026-10/Publico_Instagram.png', 'Público_Octubre_Instagram.png')

print(f"AUDIENCE_FB_ID={fb_id}")
print(f"AUDIENCE_IG_ID={ig_id}")

