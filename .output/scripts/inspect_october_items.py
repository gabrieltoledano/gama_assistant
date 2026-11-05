import os
import sys
import json

sys.stdout.reconfigure(encoding='utf-8')
from auth_google import get_drive_service, get_slides_service, get_gspread_client

drive_service = get_drive_service()
slides_service = get_slides_service()
gc = get_gspread_client()

sh = gc.open_by_key('1XkuJwNVpZRcFDW6y9dosFNb1gtfqgPOYv131cTIC4G4')
ws10 = sh.worksheet('Cal 10-26')
all_rows = ws10.get_all_values()
header = all_rows[0]

def extract_drive_id(link_str):
    if not link_str or link_str.strip() in ['-', '']:
        return None
    cleaned = link_str.strip().lstrip('-').rstrip('-')
    if 'id=' in cleaned:
        return cleaned.split('id=')[1].split('&')[0].split('/')[0]
    elif '/d/' in cleaned:
        return cleaned.split('/d/')[1].split('/')[0].split('?')[0]
    return cleaned

items_data = []
for idx, r in enumerate(all_rows[1:], start=1):
    row_dict = dict(zip(header, r))
    drive_raw = row_dict.get('Link Recurso Drive', '')
    drive_id = extract_drive_id(drive_raw)
    row_dict['_drive_id'] = drive_id
    items_data.append(row_dict)

print("\n--- DETALLES DE CADA ASSET EN DRIVE (CON USER TOKEN) ---")
for item in items_data:
    fid = item['_drive_id']
    if fid:
        try:
            finfo = drive_service.files().get(
                fileId=fid,
                fields='id, name, mimeType, parents, webViewLink, webContentLink'
            ).execute()
            item['_drive_info'] = finfo
            print(f"\n✅ Pieza {item.get('ID')} -> {finfo.get('name')} ({finfo.get('mimeType')}) - ID: {fid}")
            if finfo.get('mimeType') == 'application/vnd.google-apps.folder':
                sub_files = drive_service.files().list(
                    q=f"'{fid}' in parents and trashed=false",
                    fields='files(id, name, mimeType, webViewLink, webContentLink)'
                ).execute().get('files', [])
                item['_sub_files'] = sub_files
                for sf in sub_files:
                    print(f"      📁 Elemento interno: {sf.get('name')} ({sf.get('mimeType')}) - ID: {sf.get('id')}")
                    if sf.get('mimeType') == 'application/vnd.google-apps.folder':
                        sub_sub = drive_service.files().list(
                            q=f"'{sf.get('id')}' in parents and trashed=false",
                            fields='files(id, name, mimeType, webViewLink, webContentLink)'
                        ).execute().get('files', [])
                        for ssf in sub_sub:
                            print(f"         📄 Archivo: {ssf.get('name')} ({ssf.get('mimeType')}) - ID: {ssf.get('id')}")
        except Exception as e:
            print(f"❌ Error obteniendo info de {fid} (Pieza {item.get('ID')}): {e}")
