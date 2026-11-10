import sys
import os

sys.stdout.reconfigure(encoding='utf-8')
sys.path.append(os.path.abspath('.'))
sys.path.append(os.path.abspath('.output/Scripts'))

from auth_google import get_slides_service
import json

slides_service = get_slides_service()
pres_id = '1CeIWzJtq8C45TgYIt13P1oekEcs_N5DuNuTrZiINavg'

pres = slides_service.presentations().get(presentationId=pres_id).execute()

for idx, slide in enumerate(pres.get('slides', [])):
    print(f"\n--- Diapositiva {idx + 1} (ID: {slide.get('objectId')}) ---")
    for el in slide.get('pageElements', []):
        el_id = el.get('objectId')
        shape = el.get('shape', {})
        text_content = ""
        if 'text' in shape:
            for te in shape.get('text', {}).get('textElements', []):
                if 'textRun' in te:
                    text_content += te.get('textRun', {}).get('content', '')
        if text_content.strip():
            print(f"  Shape {el_id}: {repr(text_content.strip()[:60])}")
        image = el.get('image', {})
        if image:
            print(f"  Image {el_id}: SourceURL={image.get('sourceUrl', '')[:50]}")

