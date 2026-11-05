from google.oauth2.credentials import Credentials
from googleapiclient.discovery import build

creds = Credentials.from_authorized_user_file('.output/tokens/google_token.json')
drive_service = build('drive', 'v3', credentials=creds)

piece_folders = {
    '01': '1eL_4-Rms9nvLPCGJEyys801TMH6xwxfZ', # Motores MAN
    '02': '1gKgsbyb9jUlLu7cFeBYykTELufhFldF5', # Motor semiarmado
    '04': '1H4lyHAP5uMR8f99AAdlrcjVaztoWrCoB', # Primavera
    '05': '15yYAv045ngL9gBzddRZMDtFaBw9lILdH', # Embragues
    '06': '1tIRM2AMNozhJfLJ8kljoQGvTnEXvmY1U', # Envio Express
    '07': '1Ar4JPAxLYxZhab1bdVcGFEl9kTfUpz1m', # Sensores
}

piece_images = {}

for num, folder_id in piece_folders.items():
    # List subfolders (versions)
    v_res = drive_service.files().list(
        q=f"'{folder_id}' in parents and mimeType = 'application/vnd.google-apps.folder' and trashed = false",
        fields="files(id, name)"
    ).execute()
    versions = v_res.get('files', [])
    if versions:
        # Sort versions desc (v002 > v001)
        versions.sort(key=lambda x: x['name'], reverse=True)
        v_folder = versions[0]['id']
        print(f"Pieza {num} usa versión {versions[0]['name']}")
    else:
        v_folder = folder_id

    # List image files in v_folder
    i_res = drive_service.files().list(
        q=f"'{v_folder}' in parents and (mimeType contains 'image/' or name contains '.png' or name contains '.jpg') and trashed = false",
        fields="files(id, name, mimeType)"
    ).execute()
    imgs = i_res.get('files', [])
    if imgs:
        img_id = imgs[0]['id']
        piece_images[num] = img_id
        # Ensure public reader
        try:
            drive_service.permissions().create(fileId=img_id, body={'role': 'reader', 'type': 'anyone'}).execute()
        except:
            pass
        print(f"Pieza {num}: {imgs[0]['name']} -> ID {img_id}")

print("Mapeo completo:")
print(piece_images)
