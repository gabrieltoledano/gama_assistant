import sys
import os

sys.stdout.reconfigure(encoding='utf-8')
sys.path.append(os.path.abspath('.'))
sys.path.append(os.path.abspath('.output/Scripts'))

from auth_google import get_drive_service, get_slides_service

drive_service = get_drive_service()
slides_service = get_slides_service()

# 1. Configuración de IDs
SOURCE_PRES_ID = '10BiiEPQii2AJcyubvye6FhL0fEkfI3PQsPoj6YwcL8o'  # Reporte Septiembre 2026
OCTOBER_FOLDER_ID = '1mQxxyPgFURGI5r8bHPxdxaaoPMc5XQzE'          # Carpeta 2026-10 de RAPA
NEW_TITLE = 'RAPA - Reporte Orgánico RRSS Octubre 2026'

print(f"Clonando presentación '{SOURCE_PRES_ID}' a la carpeta '{OCTOBER_FOLDER_ID}'...")

copy_metadata = {
    'name': NEW_TITLE,
    'parents': [OCTOBER_FOLDER_ID]
}

new_file = drive_service.files().copy(
    fileId=SOURCE_PRES_ID,
    body=copy_metadata,
    fields='id, name, parents'
).execute()

new_pres_id = new_file.get('id')
print(f"Presentación clonada exitosamente con ID: {new_pres_id}")

# 2. Asignar permiso de lectura público
drive_service.permissions().create(
    fileId=new_pres_id,
    body={'role': 'reader', 'type': 'anyone'}
).execute()
print("Permisos de lectura configurados.")

# 3. Reemplazos de texto globales: Septiembre -> Octubre, Agosto -> Septiembre (como comparativa)
requests = [
    {
        'replaceAllText': {
            'replaceText': 'Octubre 2026',
            'containsText': {'text': 'Septiembre 2026', 'matchCase': True}
        }
    },
    {
        'replaceAllText': {
            'replaceText': 'Octubre',
            'containsText': {'text': 'Septiembre', 'matchCase': True}
        }
    },
    {
        'replaceAllText': {
            'replaceText': 'Septiembre',
            'containsText': {'text': 'Agosto', 'matchCase': True}
        }
    }
]

body = {'requests': requests}
res = slides_service.presentations().batchUpdate(presentationId=new_pres_id, body=body).execute()
print(f"Textos globales reemplazados ({len(res.get('replies', []))} operaciones).")

print(f"\nURL del reporte creado:\nhttps://docs.google.com/presentation/d/{new_pres_id}/edit")

