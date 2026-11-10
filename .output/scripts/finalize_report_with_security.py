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

# 1. Obtener carpeta Evidencias en Drive
q_ev = f"name = 'Evidencias' and '{client_folder_id}' in parents and mimeType = 'application/vnd.google-apps.folder' and trashed = false"
res_ev = drive.files().list(q=q_ev, fields='files(id, name)').execute()
ev_folders = res_ev.get('files', [])
ev_folder_id = ev_folders[0]['id']

# 2. Subir o actualizar 06_wordfence.png
filename = '06_wordfence.png'
filepath = os.path.join(evidencias_dir, filename)
media = MediaFileUpload(filepath, mimetype='image/png')
q_img = f"name = '{filename}' and '{ev_folder_id}' in parents and trashed = false"
exist = drive.files().list(q=q_img, fields='files(id)').execute().get('files', [])
if exist:
    f_id = exist[0]['id']
    drive.files().update(fileId=f_id, media_body=media).execute()
else:
    file_meta = {'name': filename, 'parents': [ev_folder_id]}
    f_id = drive.files().create(body=file_meta, media_body=media, fields='id').execute().get('id')

try:
    drive.permissions().create(fileId=f_id, body={'type': 'anyone', 'role': 'reader'}).execute()
except Exception:
    pass

wf_img_url = f"https://drive.google.com/uc?id={f_id}&export=download"
print(f"Wordfence Image URL: {wf_img_url}")

# 3. Reescribir el informe completo con el estado final de seguridad
texto_final = """Membranas el Francés
~ Mantenimiento WEB 10/2026 ~

ESTADO GENERAL: 🟢 OPERATIVO, ESTABLE Y 100% FINALIZADO
Sitio Web: https://gamalabs.net/elfrances/
Fecha de Ejecución: 05 y 06 de Noviembre de 2026
Período Reportado: Octubre 2026 (2026-10)

--------------------------------------------------------------------------------------------------------------------------------

DETALLE DE TAREAS EJECUTADAS

[✔] Chequeo / Instalación / Actualización de plugins esenciales
     - UpdraftPlus (Backups semanales con retención x2)
     - WP Downgrade (Control y fijación de versiones del núcleo)
     - WP Rollback (Rollback individual de plugins y temas)

[✔] Chequeo y configuración de Backups automáticos
     - Resguardo previo: DB (17 MB) + Archivos wp-content (156 MB)
     - Programación automática de copias de seguridad activada con éxito en UpdraftPlus.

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

[✔] Chequeo de Seguridad y Auditoría de Vulnerabilidades
     - Verificación criptográfica de archivos Core de WordPress: 100% íntegro (Success: WordPress installation verifies against checksums).
     - Auditoría Wordfence Security: Sin archivos infectados ni amenazas críticas activas (No new issues have been found / 0 issues).
     - Anti-Malware (GotMLS): Instalado y activo como capa secundaria de protección en servidor.

--------------------------------------------------------------------------------------------------------------------------------

~ EVIDENCIAS GRÁFICAS DE EJECUCIÓN ~

- Motor de WordPress, Temas y Plugins 100% Actualizados:

- Backups y Programación Semanal Activa en UpdraftPlus:

- Limpieza y Purgado de Caché del Sitio:

- Seguridad y Escaneo de Vulnerabilidades (Wordfence / Core Checksums):

- Verificación de Portada y Navegabilidad en Producción:

"""

# Vaciar contenido previo
doc = docs.documents().get(documentId=doc_id).execute()
end_index = doc.get('body', {}).get('content', [])[-1]['endIndex'] - 1

docs.documents().batchUpdate(documentId=doc_id, body={
    'requests': [
        {'deleteContentRange': {'range': {'startIndex': 1, 'endIndex': end_index}}},
        {'insertText': {'location': {'index': 1}, 'text': texto_final}}
    ]
}).execute()

# Obtener IDs de las otras imágenes ya subidas
q_all = f"'{ev_folder_id}' in parents and trashed = false"
all_files = drive.files().list(q=q_all, fields='files(id, name)').execute().get('files', [])
uris = {f['name']: f"https://drive.google.com/uc?id={f['id']}&export=download" for f in all_files}

# Insertar las 5 imágenes
doc_refreshed = docs.documents().get(documentId=doc_id).execute()
full_text = ""
for el in doc_refreshed.get('body', {}).get('content', []):
    if 'paragraph' in el:
        for p in el['paragraph']['elements']:
            if 'textRun' in p:
                full_text += p['textRun']['content']

markers = [
    ("Motor de WordPress, Temas y Plugins 100% Actualizados:\n\n", uris.get('01_actualizaciones.png')),
    ("Backups y Programación Semanal Activa en UpdraftPlus:\n\n", uris.get('02_backups.png')),
    ("Limpieza y Purgado de Caché del Sitio:\n\n", uris.get('03_cache.png')),
    ("Seguridad y Escaneo de Vulnerabilidades (Wordfence / Core Checksums):\n\n", wf_img_url),
    ("Verificación de Portada y Navegabilidad en Producción:\n\n", uris.get('05_portada.png'))
]

img_requests = []
for marker, img_url in reversed(markers):
    if img_url:
        pos = full_text.find(marker)
        if pos != -1:
            idx = pos + len(marker)
            img_requests.append({
                'insertInlineImage': {
                    'location': {'index': idx},
                    'uri': img_url,
                    'objectSize': {
                        'width': {'magnitude': 460, 'unit': 'PT'},
                        'height': {'magnitude': 260, 'unit': 'PT'}
                    }
                }
            })

docs.documents().batchUpdate(documentId=doc_id, body={'requests': img_requests}).execute()

# Aplicar estilos tipográficos finales
doc_styled = docs.documents().get(documentId=doc_id).execute()
style_requests = []
for el in doc_styled.get('body', {}).get('content', []):
    if 'paragraph' in el:
        p = el['paragraph']
        for elem in p.get('elements', []):
            start = elem.get('startIndex')
            end = elem.get('endIndex')
            t = elem.get('textRun', {}).get('content', '')
            if 'Membranas el Francés' in t:
                style_requests.append({'updateTextStyle': {'range': {'startIndex': start, 'endIndex': end}, 'textStyle': {'bold': True, 'fontSize': {'magnitude': 22, 'unit': 'PT'}, 'foregroundColor': {'color': {'rgbColor': {'red': 0.05, 'green': 0.15, 'blue': 0.3}}}}, 'fields': 'bold,fontSize,foregroundColor'}})
            elif '~ Mantenimiento WEB' in t:
                style_requests.append({'updateTextStyle': {'range': {'startIndex': start, 'endIndex': end}, 'textStyle': {'bold': True, 'fontSize': {'magnitude': 14, 'unit': 'PT'}, 'foregroundColor': {'color': {'rgbColor': {'red': 0.3, 'green': 0.3, 'blue': 0.3}}}}, 'fields': 'bold,fontSize,foregroundColor'}})
            elif 'DETALLE DE TAREAS EJECUTADAS' in t or 'EVIDENCIAS GRÁFICAS DE EJECUCIÓN' in t:
                style_requests.append({'updateTextStyle': {'range': {'startIndex': start, 'endIndex': end}, 'textStyle': {'bold': True, 'fontSize': {'magnitude': 13, 'unit': 'PT'}, 'foregroundColor': {'color': {'rgbColor': {'red': 0.05, 'green': 0.15, 'blue': 0.3}}}}, 'fields': 'bold,fontSize,foregroundColor'}})
            elif t.startswith('- '):
                style_requests.append({'updateTextStyle': {'range': {'startIndex': start, 'endIndex': end}, 'textStyle': {'bold': True, 'fontSize': {'magnitude': 11, 'unit': 'PT'}, 'foregroundColor': {'color': {'rgbColor': {'red': 0.1, 'green': 0.2, 'blue': 0.4}}}}, 'fields': 'bold,fontSize,foregroundColor'}})

if style_requests:
    docs.documents().batchUpdate(documentId=doc_id, body={'requests': style_requests}).execute()

print("INFORME FINAL ACTUALIZADO EXITOSAMENTE.")

