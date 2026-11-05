import sys
import os
import json
import time

sys.stdout.reconfigure(encoding='utf-8')
from auth_google import get_drive_service

drive = get_drive_service()

assets = {
    '01': ['1w_T_h7YGVfy7b_QPY1nBPJwTx1SlwBMi'],
    '02': ['1AEtjBtDRZQ7ymZEw_OS36JSVgsDVA9Xd'],
    '03': ['1n1WO42azZB3DN-G13VVtCTVKlBPBkcur'],
    '04': [
        '1etIfMBzCLDabGboEtsUOJIM90awHOAyg',
        '1WzL0oWSFUiboiu5t_nHUJxugFD4-QMO1',
        '1zyu3gv64nXp-A2BF-fW5XzMOU8-P90ap'
    ],
    '05': ['1Cbaxx5HNzUrhuDgRJ3bC9TvqObNXi-FX'],
    '06': ['1hGMka-_AZKcOpMPouQDGKPUuuVY0LfMN'],
    '07': [
        '1ZZ2WyFflmOd-I4RFp4onR8ASnQZoecyQ',
        '1sSH5T5ACBrkE_T7gsxgmcY8XPJB1pau_',
        '18QTKE41459wPCOytY8uV3TzbTShgyvsT'
    ],
    '08': ['1vrU7-i6iAL6uFH84QQE1w6nzkH2-Ia9D']
}

for pid, ids in assets.items():
    for fid in ids:
        f = drive.files().get(fileId=fid, fields='id, name').execute()
        perms = drive.permissions().list(fileId=fid).execute().get('permissions', [])
        has_anyone = any(p.get('type') == 'anyone' for p in perms)
        print(f"Pieza {pid}: {f['name']} (ID: {fid}) - anyone={has_anyone}")
        if not has_anyone:
            try:
                drive.permissions().create(fileId=fid, body={'type': 'anyone', 'role': 'reader'}).execute()
                print(f"   -> Permiso reader agregado a {fid}")
            except Exception as e:
                print(f"   -> Error agregando permiso: {e}")
