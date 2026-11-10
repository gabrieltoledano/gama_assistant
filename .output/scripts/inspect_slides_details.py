import json, sys
from google.oauth2.credentials import Credentials
from googleapiclient.discovery import build

sys.stdout.reconfigure(encoding='utf-8')

creds = Credentials.from_authorized_user_file('.output/Tokens/google_token.json')
slides = build('slides', 'v1', credentials=creds)
pres_id = '17YLNh4oFEy-HY3J8ijlc_aRXhBrYU8ZQtzelnv9YdIQ'

p = slides.presentations().get(presentationId=pres_id).execute()

for idx, slide in enumerate(p.get('slides', [])):
    images = []
    texts = []
    for el in slide.get('pageElements', []):
        if 'image' in el:
            images.append({
                'id': el['objectId'],
                'url': el['image'].get('contentUrl', ''),
                'sourceUrl': el['image'].get('sourceUrl', ''),
                'transform': el.get('transform', {}),
                'size': el.get('size', {})
            })
        if 'shape' in el and 'text' in el['shape']:
            txt = "".join([t.get('textRun', {}).get('content', '') for t in el['shape']['text'].get('textElements', [])])
            if txt.strip():
                texts.append(txt.strip()[:40].replace('\n', ' '))
    print(f"=== Diapositiva {idx+1} (ID: {slide['objectId']}) ===")
    print(f"Textos: {texts[:2]}")
    print(f"Cant imagenes: {len(images)}")
    for img in images:
        print(f"   IMG ID: {img['id']} | Size: {img['size']} | Transform: {img['transform']}")
