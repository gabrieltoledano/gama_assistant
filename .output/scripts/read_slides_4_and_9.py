import sys
import os

sys.stdout.reconfigure(encoding='utf-8')
sys.path.append(os.path.abspath('.'))
sys.path.append(os.path.abspath('.output/scripts'))

from auth_google import get_slides_service

s = get_slides_service()
p = s.presentations().get(presentationId='1CeIWzJtq8C45TgYIt13P1oekEcs_N5DuNuTrZiINavg').execute()

for s_idx in [3, 8]: # slide 4 (IG) y slide 9 (FB)
    slide = p['slides'][s_idx]
    print(f"\n=== Diapositiva {s_idx + 1} ===")
    for el in slide['pageElements']:
        if 'shape' in el and 'text' in el['shape']:
            t = ''.join([te.get('textRun',{}).get('content','') for te in el['shape']['text']['textElements']])
            if t.strip():
                print(f"  {el['objectId']}: {repr(t.strip())}")

