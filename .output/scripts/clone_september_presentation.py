import json
from auth_google import get_drive_service, get_slides_service

drive_service = get_drive_service()
slides_service = get_slides_service()

source_pres_id = '15CrO_9hFGp3O1uoT205bLesq3Yks3u6BIOpjTZdal2U' # Agosto 2026
dest_folder_id = '1jzq7Mf5nHqoF960DQgUwGYREk1A68nwj' # Carpeta pedida por el usuario
new_title = 'RAPA - Reporte Orgánico RRSS Septiembre 2026'

print(f"1. Clonando presentación {source_pres_id}...")
copy_body = {
    'name': new_title,
    'parents': [dest_folder_id]
}
new_file = drive_service.files().copy(fileId=source_pres_id, body=copy_body, fields='id, name').execute()
new_pres_id = new_file.get('id')
print(f"Copia creada exitosamente con ID: {new_pres_id}")

# Otorgar permisos de lectura/edición si hiciera falta
try:
    drive_service.permissions().create(fileId=new_pres_id, body={'role': 'reader', 'type': 'anyone'}).execute()
except:
    pass

# Inspeccionar elementos de la nueva presentación para mapear objectIds
pres = slides_service.presentations().get(presentationId=new_pres_id).execute()
slides = pres.get('slides', [])
print(f"Total diapositivas: {len(slides)}")

# Guardar estructura en json temporal para inspección rápida
with open('.output/Scripts/cloned_slides_structure.json', 'w', encoding='utf-8') as f:
    json.dump(slides, f, ensure_ascii=False, indent=2)

print("Estructura guardada en cloned_slides_structure.json")
print(f"URL preliminar: https://docs.google.com/presentation/d/{new_pres_id}/edit")
