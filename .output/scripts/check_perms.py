import json, sys, os
from google.oauth2.credentials import Credentials
from googleapiclient.discovery import build

sys.stdout.reconfigure(encoding='utf-8')

creds = Credentials.from_authorized_user_file('.output/tokens/google_token.json')
drive = build('drive', 'v3', credentials=creds)

files_to_check = [
    '1naPMtIrXOoZzB-pciX-QApYQtfYcwm_U', # 01 v002
    '1L7u3zFpTCcW9rXZKGAR0hAn9CsRwOiCc', # 02 v002 01
    '1gVMg6KSSm-ecSE_u3e1D39MukIhcSwfD', # 02 v002 02
    '1TC4-518u6j6Qoilj5ApherCHnxJUQ0pz', # 02 v002 03
    '1mShk4ATgMeovxQsmu3DplXTNb7gHuHy7', # 05 v002 01
    '1NhvcgpM_gDF0TI7DG-Y83iqrTBUfyzmS', # 05 v002 02
    '1j4sXQedQM0cXIggpwmjB6xEyUT5wLur0', # 05 v002 03
    '1fzfzZ-0qbYznZjMUqSHiQJyzmyPWB0u8', # 06 encuesta v001
]

for fid in files_to_check:
    f = drive.files().get(fileId=fid, fields='id, name, permissions, webViewLink, webContentLink').execute()
    perms = drive.permissions().list(fileId=fid).execute().get('permissions', [])
    print(f"File: {f['name']} ({fid})")
    print(f"   Perms: {[p.get('type') + ':' + p.get('role') for p in perms]}")
    # Asegurar permiso 'anyone' 'reader'
    has_anyone = any(p.get('type') == 'anyone' for p in perms)
    if not has_anyone:
        print(f"   -> AGREGANDO anyone reader a {f['name']}")
        drive.permissions().create(fileId=fid, body={'type': 'anyone', 'role': 'reader'}).execute()
