import sys
import os

sys.stdout.reconfigure(encoding='utf-8')
sys.path.append(os.path.abspath('.'))
sys.path.append(os.path.abspath('.output/Scripts'))

from auth_google import get_drive_service

drive = get_drive_service()

folder_oct = '1mQxxyPgFURGI5r8bHPxdxaaoPMc5XQzE'
res = drive.files().list(
    q=f"'{folder_oct}' in parents and mimeType = 'application/vnd.google-apps.folder' and trashed = false",
    fields="files(id, name)"
).execute()

folders = res.get('files', [])
print("Subcarpetas encontradas en Octubre:")
for f in sorted(folders, key=lambda x: x['name']):
    # get v002 or v001
    sub_res = drive.files().list(
        q=f"'{f['id']}' in parents and mimeType = 'application/vnd.google-apps.folder' and trashed = false",
        fields="files(id, name)"
    ).execute()
    subs = sorted(sub_res.get('files', []), key=lambda x: x['name'], reverse=True)
    target_f = subs[0]['id'] if subs else f['id']
    target_name = subs[0]['name'] if subs else 'root'
    
    # get images
    img_res = drive.files().list(
        q=f"'{target_f}' in parents and trashed = false",
        fields="files(id, name, mimeType)"
    ).execute()
    imgs = [i for i in img_res.get('files', []) if 'image' in i['mimeType'] or i['name'].endswith(('.png', '.jpg'))]
    if imgs:
        print(f"Pieza {f['name']} ({target_name}): {imgs[0]['name']} -> ID: {imgs[0]['id']}")
        # Asegurar permisos públicos
        try:
            drive.permissions().create(fileId=imgs[0]['id'], body={'role': 'reader', 'type': 'anyone'}).execute()
        except:
            pass

