import sys
import os
from googleapiclient.http import MediaFileUpload

sys.path.append(r'w:\gama_assistant\.output\Scripts')
from auth_google import get_drive_service, get_docs_service

drive = get_drive_service()
docs = get_docs_service()

doc_id = '1g9kvbwlUPUm9kNrJcGEVPw6LCrj31gyZ-k6ODNei7Jw'
client_folder_id = '1dZlFFmNfG60hThL0pLZjmUKSSNQehocv'
evidencias_dir = r'w:\gama_assistant\.output\Mantenimientos\evidencias\Membranas_el_Frances'

# 1. Crear subcarpeta de evidencias en Drive si no existe
q_ev = f"name = 'Evidencias' and '{client_folder_id}' in parents and mimeType = 'application/vnd.google-apps.folder' and trashed = false"
res_ev = drive.files().list(q=q_ev, fields='files(id, name)').execute()
ev_folders = res_ev.get('files', [])

if ev_folders:
    ev_folder_id = ev_folders[0]['id']
else:
    meta_ev = {'name': 'Evidencias', 'mimeType': 'application/vnd.google-apps.folder', 'parents': [client_folder_id]}
    ev_folder_id = drive.files().create(body=meta_ev, fields='id').execute().get('id')

print(f"Evidencias Folder ID: {ev_folder_id}")

# 2. Subir capturas a Google Drive con permiso de lectura pública para incrustar en Docs
images = [
    ('01_actualizaciones.png', 'Evidencia - Motor y Plugins Actualizados'),
    ('02_backups.png', 'Evidencia - UpdraftPlus Backups Semanales'),
    ('03_cache.png', 'Evidencia - Borrado y Gestion de Cache'),
    ('05_portada.png', 'Evidencia - Portada Web Operativa')
]

uploaded_uris = {}

for filename, title in images:
    filepath = os.path.join(evidencias_dir, filename)
    media = MediaFileUpload(filepath, mimetype='image/png')
    file_meta = {
        'name': f"{filename}",
        'parents': [ev_folder_id]
    }
    # Buscar si ya existe
    q_img = f"name = '{filename}' and '{ev_folder_id}' in parents and trashed = false"
    exist = drive.files().list(q=q_img, fields='files(id)').execute().get('files', [])
    if exist:
        f_id = exist[0]['id']
        drive.files().update(fileId=f_id, media_body=media).execute()
    else:
        f_id = drive.files().create(body=file_meta, media_body=media, fields='id').execute().get('id')
    
    # Hacer público para que Google Docs API pueda acceder a la imagen
    try:
        drive.permissions().create(fileId=f_id, body={'type': 'anyone', 'role': 'reader'}).execute()
    except Exception:
        pass
    
    uploaded_uris[filename] = f"https://drive.google.com/uc?id={f_id}&export=download"
    print(f"Uploaded {filename}: ID={f_id}")

# 3. Vaciar y estructurar el Google Doc con la nueva estética
doc = docs.documents().get(documentId=doc_id).execute()
body_content = doc.get('body', {}).get('content', [])
end_index = body_content[-1]['endIndex'] - 1

requests = []
if end_index > 1:
    requests.append({
        'deleteContentRange': {
            'range': {
                'startIndex': 1,
                'endIndex': end_index
            }
        }
    })

# Formatear el contenido estilizado
texto_informe = """Membranas el Francés
~ Mantenimiento WEB 10/2026 ~

ESTADO GENERAL: 🟢 OPERATIVO, ESTABLE Y ACTUALIZADO
Sitio Web: https://gamalabs.net/elfrances/
Fecha de Ejecución: 05 de Noviembre de 2026
Período Reportado: Octubre 2026 (2026-10)

--------------------------------------------------------------------------------------------------------------------------------

DETALLE DE TAREAS EJECUTADAS

[✔] Chequeo / Instalación / Actualización de plugins esenciales
     - UpdraftPlus (Backups semanales con retención x2)
     - WP Downgrade (Control y fijación de versiones del núcleo)
     - WP Rollback (Rollback individual de plugins y temas)

[✔] Chequeo y configuración de Backups automáticos
     - Resguardo previo: DB (17 MB) + Archivos wp-content (156 MB)
     - Programación automática de copias de seguridad activada con éxito.

[✔] Actualización de Motor de WordPress (Core)
     - Actualizado de versión 6.1.1 a 7.1.4 (es_AR)
     - Base de datos actualizada con éxito a db version 61833.

[✔] Actualización de Plugins
     - Elementor: 3.11.1 -> 4.4.0
     - Yoast SEO: 19.4 -> 28.9
     - WPForms Lite: 1.6.8.1 -> 2.0.4
     - Database for WPForms: 1.0.4 -> 1.1.1
     - Easy WP SMTP: 1.4.7 -> 2.15.1
     - Astra Starter Templates: 3.1.25 -> 4.7.10
     - Duplicator: 1.4.2 -> 5.1.1
     - Header & Footer Elementor: 1.6.3 -> 2.9.6
     - Universal Google Analytics: 1.3.7 -> 1.6

[✔] Actualización de Tema Gráfico
     - Tema Activo Astra actualizado de versión 3.6.8 a 4.14.2.

[✔] Chequeo y Purgado de Caché
     - Limpieza y optimización integral de memoria y caché (WP Fastest Cache).

[✔] Chequeo SMTP y Formularios de Contacto
     - Verificación de credenciales SMTP activas y almacenamiento de envíos en base de datos.

[✔] Chequeo de Seguridad y Escaneos
     - Verificación criptográfica de archivos Core de WordPress (100% íntegro).
     - Wordfence Security y Anti-Malware (GotMLS) instalados, con firmas actualizadas y escaneos de segundo plano en ejecución.

--------------------------------------------------------------------------------------------------------------------------------

~ EVIDENCIAS GRÁFICAS DE EJECUCIÓN ~

- Motor de WordPress, Temas y Plugins 100% Actualizados:

- Backups y Programación Semanal Activa en UpdraftPlus:

- Limpieza y Purgado de Caché del Sitio:

- Verificación de Portada y Navegabilidad en Producción:

"""

requests.append({
    'insertText': {
        'location': {'index': 1},
        'text': texto_informe
    }
})

docs.documents().batchUpdate(documentId=doc_id, body={'requests': requests}).execute()
print("Texto estructurado insertado con éxito.")

# 4. Insertar las imágenes en los puntos exactos de las evidencias
doc_refreshed = docs.documents().get(documentId=doc_id).execute()
full_text = ""
for el in doc_refreshed.get('body', {}).get('content', []):
    if 'paragraph' in el:
        for p in el['paragraph']['elements']:
            if 'textRun' in p:
                full_text += p['textRun']['content']

img_requests = []
markers = [
    ("Motor de WordPress, Temas y Plugins 100% Actualizados:\n\n", '01_actualizaciones.png'),
    ("Backups y Programación Semanal Activa en UpdraftPlus:\n\n", '02_backups.png'),
    ("Limpieza y Purgado de Caché del Sitio:\n\n", '03_cache.png'),
    ("Verificación de Portada y Navegabilidad en Producción:\n\n", '05_portada.png')
]

for marker, img_key in reversed(markers):
    pos = full_text.find(marker)
    if pos != -1:
        insert_idx = pos + len(marker)
        img_url = uploaded_uris[img_key]
        img_requests.append({
            'insertInlineImage': {
                'location': {'index': insert_idx},
                'uri': img_url,
                'objectSize': {
                    'width': {'magnitude': 460, 'unit': 'PT'},
                    'height': {'magnitude': 260, 'unit': 'PT'}
                }
            }
        })

if img_requests:
    docs.documents().batchUpdate(documentId=doc_id, body={'requests': img_requests}).execute()
    print("Imágenes de evidencia insertadas en el Google Doc.")

print("PROCESO DE REPORTE VISUAL COMPLETADO.")

