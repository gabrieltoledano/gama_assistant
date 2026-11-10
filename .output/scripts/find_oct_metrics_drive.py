import sys
import os

sys.stdout.reconfigure(encoding='utf-8')
sys.path.append(os.path.abspath('.'))
sys.path.append(os.path.abspath('.output/Scripts'))

from auth_google import get_drive_service

drive = get_drive_service()

queries = [
    "name contains 'Publico' or name contains 'Público'",
    "name contains 'csv' or mimeType = 'text/csv'",
    "name contains 'Octubre' and mimeType contains 'image'",
    "name contains 'Oct-'"
]

for q_text in queries:
    print(f"\n--- Query: {q_text} ---")
    try:
        res = drive.files().list(
            q=f"({q_text}) and trashed = false",
            fields="files(id, name, mimeType, parents, createdTime)",
            pageSize=20
        ).execute()
        for f in res.get('files', []):
            print(f"[{f.get('createdTime')}] {f.get('name')} ({f.get('mimeType')}) -> ID: {f.get('id')} | Parents: {f.get('parents')}")
    except Exception as e:
        print(f"Error: {e}")

