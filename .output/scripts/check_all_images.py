import json, sys
from google.oauth2.credentials import Credentials
from googleapiclient.discovery import build

sys.stdout.reconfigure(encoding='utf-8')

creds = Credentials.from_authorized_user_file('.output/Tokens/google_token.json')
slides = build('slides', 'v1', credentials=creds)
pres_id = '17YLNh4oFEy-HY3J8ijlc_aRXhBrYU8ZQtzelnv9YdIQ'

p = slides.presentations().get(presentationId=pres_id).execute()

for idx, slide in enumerate(p.get('slides', [])):
    print(f"--- Slide {idx+1} ({slide['objectId']}) ---")
    for el in slide.get('pageElements', []):
        if 'image' in el:
            print(f"  Image ID: {el['objectId']} | Size: {el.get('size')} | Transform: {el.get('transform')}")
