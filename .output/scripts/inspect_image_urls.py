import json, sys
from google.oauth2.credentials import Credentials
from googleapiclient.discovery import build

sys.stdout.reconfigure(encoding='utf-8')

creds = Credentials.from_authorized_user_file('.output/tokens/google_token.json')
slides = build('slides', 'v1', credentials=creds)
pres_id = '17YLNh4oFEy-HY3J8ijlc_aRXhBrYU8ZQtzelnv9YdIQ'

p = slides.presentations().get(presentationId=pres_id).execute()

for idx, slide in enumerate(p.get('slides', [])):
    if idx in [1, 3, 6]: # Slide 2 (overview), Slide 4 (pieza 02), Slide 7 (pieza 05)
        print(f"=== Slide {idx+1} ===")
        for el in slide.get('pageElements', []):
            if 'image' in el:
                img = el['image']
                print(f"ID: {el['objectId']}")
                print(f"  ContentUrl: {img.get('contentUrl')}")
                print(f"  SourceUrl: {img.get('sourceUrl')}")
                print(f"  ImageProperties: {img.get('imageProperties')}")
