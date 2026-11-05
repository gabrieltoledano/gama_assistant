import os
import mimetypes
from googleapiclient.http import MediaFileUpload
from auth_google import get_drive_service

drive_service = get_drive_service()

def upload_image(file_path, folder_id):
    file_name = os.path.basename(file_path)
    mime_type, _ = mimetypes.guess_type(file_path)
    if not mime_type:
        mime_type = 'image/png'
    
    file_metadata = {
        'name': file_name,
        'parents': [folder_id]
    }
    media = MediaFileUpload(file_path, mimetype=mime_type)
    file = drive_service.files().create(body=file_metadata, media_body=media, fields='id').execute()
    file_id = file.get('id')
    
    # Hacer público para que Google Slides API pueda descargarlo
    drive_service.permissions().create(fileId=file_id, body={'role': 'reader', 'type': 'anyone'}).execute()
    print(f"Subido {file_name} -> ID: {file_id}")
    return file_id

# Subir capturas de público a la carpeta de Septiembre
sept_folder = '1zmFfxQWxzx2HhoW8otCoq8UKZl1ciQKW'
pub_fb_id = upload_image('.output/Marketing/Rapa/assets/Público.png', sept_folder)
pub_ig_id = upload_image('.output/Marketing/Rapa/assets/Público_IG.png', sept_folder)

print(f"Facebook Audience Image ID: {pub_fb_id}")
print(f"Instagram Audience Image ID: {pub_ig_id}")
