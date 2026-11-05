import os
import sys
import json
import time
import re
sys.stdout.reconfigure(encoding='utf-8')
from auth_google import get_drive_service, get_slides_service, get_gspread_client

drive_service = get_drive_service()
slides_service = get_slides_service()
gc = get_gspread_client()

RAPA_FOLDER_ID = '1yhIwHJ-2bjkvntIAfWVSaUmsOPsaWdWW'
NOV_FOLDER_ID = '1N_qrh6RiTK6-CMCPsUKZP-gKU73OPfoR'

def ensure_public(file_id):
    try:
        drive_service.permissions().create(fileId=file_id, body={'role': 'reader', 'type': 'anyone'}).execute()
    except Exception:
        pass
    return f'https://lh3.googleusercontent.com/d/{file_id}'

# 1. Leer Cal 11-26
sh = gc.open_by_key('1XkuJwNVpZRcFDW6y9dosFNb1gtfqgPOYv131cTIC4G4')
ws11 = sh.worksheet('Cal 11-26')
all_rows = ws11.get_all_values()
header = all_rows[0]

pieces_by_id = {}
for r in all_rows[1:]:
    p = dict(zip(header, r))
    pid = p.get('ID', '').strip()
    if pid:
        pieces_by_id[pid] = p

print(f"Leídas {len(pieces_by_id)} piezas desde Cal 11-26.")

# 2. Mapeo de assets visuales en Drive (2026-11)
# 01: Story (2 secuencias) -> 1vXeAJ4gbobwDsyOzwwdncvxQkzEWAXJ9, 1fYvr4P0r4oH2Y9kcqBpwlyPcRZDbKdwt
# 02: Reel Poster -> 1ESucRxwyoiWrVNCQ1k8FpDbuy1vsEron
# 03: Carrusel 2 slides -> 1eyomh-u8lScixJJj5YW7vzYyy2t4NJfj, 170hLTGrCMtnTxMlqTJqCCJVRE7INbWsY
# 04: Story 2 secuencias -> 1gIO8Ne_WXmCO48ADSc8IGQrHjxcp4h3o, 1tL01s536eysV1FIxoNo7lqpPBAe2dgEr
# 05: Carrusel 3 slides -> 1LfamOtrulq7lja7X_eZoKkLh5qMmspAS, 1kQiZNyS9Eee3levBwlV0d8IO2OszT9rb, 1NMqONYBzQkdC67ve9za9N_ZayBDlbj_C
# 06: Placa Estática -> 17w8TraTqVFGLa517SEHxAz7h8plMXTC2
# 07: En proceso (sin asset)
# 08: Story 2 secuencias -> 13KeoYiPuBADssSOrxBWRDEVrB__mYRkM, 1UXbESCVw4uqUx68S2oWDbQe0KuFONl2l

assets_map = {
    "01": ["1oNjupMUUqtBMqQ2rs0bRs3lE62679nzN", "1VKTDb3NuzHClKoLUGEz82tfxD6_tI-Ab"], # _demo_01 y _demo_02
    "02": ["1ESucRxwyoiWrVNCQ1k8FpDbuy1vsEron"],
    "03": ["1eyomh-u8lScixJJj5YW7vzYyy2t4NJfj", "170hLTGrCMtnTxMlqTJqCCJVRE7INbWsY"],
    "04": ["1k1Ord7rDuJC-QVSgfO0i33EuqaL4QUGs", "1kY9RxaS3lCJt5Iyflxkx5wCoywKfq01x"], # _demo_01 y _demo_02
    "05": ["1LfamOtrulq7lja7X_eZoKkLh5qMmspAS", "1kQiZNyS9Eee3levBwlV0d8IO2OszT9rb", "1NMqONYBzQkdC67ve9za9N_ZayBDlbj_C"],
    "06": ["17w8TraTqVFGLa517SEHxAz7h8plMXTC2"],
    "07": ["1t45MxSrg_QjgNIA8uuL9vS-2ABMnXMNZ"], # Poster Video Reel
    "08": ["1_EQuNzNkwtG8YJuCffI7xzStY3NbMS-Z", "1RaYaHOWbgvXwhxZWwlKvTCE4ya7o7Mp5"]  # _demo_01 y _demo_02
}

print("Asegurando permisos públicos en assets...")
image_urls = {}
for k, ids in assets_map.items():
    image_urls[k] = [ensure_public(i) for i in ids]
print("Assets verificados y URLs preparadas.")

# 3. Crear o limpiar Presentación
pres_title = "RAPA - Calendario Noviembre 2026 RRSS"
pres_res = drive_service.files().list(
    q=f"'{NOV_FOLDER_ID}' in parents and name='{pres_title}' and mimeType='application/vnd.google-apps.presentation' and trashed=false",
    fields='files(id, name)'
).execute()
pres_files = pres_res.get('files', [])

if pres_files:
    pres_id = pres_files[0]['id']
    print(f"Usando presentación existente: {pres_id}")
    pres = slides_service.presentations().get(presentationId=pres_id).execute()
    del_reqs = [{'deleteObject': {'objectId': s['objectId']}} for s in pres.get('slides', [])[1:]]
    if del_reqs:
        slides_service.presentations().batchUpdate(presentationId=pres_id, body={'requests': del_reqs}).execute()
    first_slide = slides_service.presentations().get(presentationId=pres_id).execute()['slides'][0]
    del_elem_reqs = [{'deleteObject': {'objectId': el['objectId']}} for el in first_slide.get('pageElements', [])]
    if del_elem_reqs:
        slides_service.presentations().batchUpdate(presentationId=pres_id, body={'requests': del_elem_reqs}).execute()
else:
    pres = slides_service.presentations().create(body={'title': pres_title}).execute()
    pres_id = pres.get('presentationId')
    file = drive_service.files().get(fileId=pres_id, fields='parents').execute()
    prev_parents = ",".join(file.get('parents', []))
    drive_service.files().update(
        fileId=pres_id,
        addParents=NOV_FOLDER_ID,
        removeParents=prev_parents,
        fields='id, parents'
    ).execute()
    print(f"Nueva presentación creada: {pres_id}")

# Asegurar permisos públicos de lectura para compartir
drive_service.permissions().create(fileId=pres_id, body={'role': 'reader', 'type': 'anyone'}).execute()

pres = slides_service.presentations().get(presentationId=pres_id).execute()
first_slide_id = pres['slides'][0]['objectId']

# Constantes de diseño
COLOR_NAVY = {'red': 0.04, 'green': 0.10, 'blue': 0.20}      # #0A1931
COLOR_BLUE = {'red': 0.00, 'green': 0.35, 'blue': 0.65}      # #005A9C
COLOR_LIGHT_BG = {'red': 0.96, 'green': 0.97, 'blue': 0.98}  # #F4F7FA
COLOR_CARD_BG = {'red': 0.98, 'green': 0.99, 'blue': 1.00}   # #FAFCFF
COLOR_BORDER = {'red': 0.85, 'green': 0.88, 'blue': 0.92}    # #D9E1EB
COLOR_TEXT_MAIN = {'red': 0.10, 'green': 0.15, 'blue': 0.25} # #1A2640
COLOR_TEXT_MUTED = {'red': 0.35, 'green': 0.40, 'blue': 0.48}# #5A667A
COLOR_ORANGE = {'red': 0.95, 'green': 0.40, 'blue': 0.10}    # #F26522
COLOR_WHITE = {'red': 1.0, 'green': 1.0, 'blue': 1.0}
COLOR_YELLOW_BG = {'red': 1.0, 'green': 0.96, 'blue': 0.88} # Alerta En Proceso
COLOR_YELLOW_BORDER = {'red': 0.92, 'green': 0.70, 'blue': 0.20}

def utf16_len(s):
    return len(s.encode('utf-16-le')) // 2

def build_styled_text_requests(object_id, segments):
    full_text = "".join([s['text'] for s in segments])
    reqs = [{'insertText': {'objectId': object_id, 'text': full_text}}]
    cursor = 0
    for s in segments:
        text = s['text']
        s_len = utf16_len(text)
        if s_len > 0 and 'style' in s and s['style']:
            reqs.append({
                'updateTextStyle': {
                    'objectId': object_id,
                    'textRange': {
                        'type': 'FIXED_RANGE',
                        'startIndex': cursor,
                        'endIndex': cursor + s_len
                    },
                    'style': s['style'],
                    'fields': s.get('fields', 'bold,fontSize,foregroundColor,fontFamily')
                }
            })
        cursor += s_len
    return reqs

requests = []

# ==============================================================================
# SLIDE 1: PORTADA EJECUTIVA
# ==============================================================================
requests.extend([
    {
        'createShape': {
            'objectId': 'cover_bg',
            'shapeType': 'RECTANGLE',
            'elementProperties': {
                'pageObjectId': first_slide_id,
                'size': {'width': {'magnitude': 9144000, 'unit': 'EMU'}, 'height': {'magnitude': 5143500, 'unit': 'EMU'}},
                'transform': {'scaleX': 1, 'scaleY': 1, 'translateX': 0, 'translateY': 0, 'unit': 'EMU'}
            }
        }
    },
    {
        'updateShapeProperties': {
            'objectId': 'cover_bg',
            'shapeProperties': {
                'shapeBackgroundFill': {'solidFill': {'color': {'rgbColor': COLOR_NAVY}}},
                'outline': {'propertyState': 'NOT_RENDERED'}
            },
            'fields': 'shapeBackgroundFill,outline'
        }
    },
    {
        'createShape': {
            'objectId': 'cover_accent',
            'shapeType': 'RECTANGLE',
            'elementProperties': {
                'pageObjectId': first_slide_id,
                'size': {'width': {'magnitude': 9144000, 'unit': 'EMU'}, 'height': {'magnitude': 120000, 'unit': 'EMU'}},
                'transform': {'scaleX': 1, 'scaleY': 1, 'translateX': 0, 'translateY': 0, 'unit': 'EMU'}
            }
        }
    },
    {
        'updateShapeProperties': {
            'objectId': 'cover_accent',
            'shapeProperties': {
                'shapeBackgroundFill': {'solidFill': {'color': {'rgbColor': COLOR_ORANGE}}},
                'outline': {'propertyState': 'NOT_RENDERED'}
            },
            'fields': 'shapeBackgroundFill,outline'
        }
    },
    {
        'createShape': {
            'objectId': 'cover_text_box',
            'shapeType': 'TEXT_BOX',
            'elementProperties': {
                'pageObjectId': first_slide_id,
                'size': {'width': {'magnitude': 7800000, 'unit': 'EMU'}, 'height': {'magnitude': 3400000, 'unit': 'EMU'}},
                'transform': {'scaleX': 1, 'scaleY': 1, 'translateX': 672000, 'translateY': 1000000, 'unit': 'EMU'}
            }
        }
    }
])

cover_segments = [
    {
        'text': "RAPA SACIF\n",
        'style': {'bold': True, 'fontSize': {'magnitude': 18, 'unit': 'PT'}, 'foregroundColor': {'opaqueColor': {'rgbColor': COLOR_ORANGE}}, 'fontFamily': 'Montserrat'},
        'fields': 'bold,fontSize,foregroundColor,fontFamily'
    },
    {
        'text': "CALENDARIO EDITORIAL - NOVIEMBRE 2026\n",
        'style': {'bold': True, 'fontSize': {'magnitude': 24, 'unit': 'PT'}, 'foregroundColor': {'opaqueColor': {'rgbColor': COLOR_WHITE}}, 'fontFamily': 'Montserrat'},
        'fields': 'bold,fontSize,foregroundColor,fontFamily'
    },
    {
        'text': "Propuesta Integral de Contenidos y Producción Audiovisual para Redes Sociales\n\n",
        'style': {'bold': False, 'fontSize': {'magnitude': 14, 'unit': 'PT'}, 'foregroundColor': {'opaqueColor': {'rgbColor': {'red': 0.8, 'green': 0.88, 'blue': 1.0}}}, 'fontFamily': 'Roboto'},
        'fields': 'bold,fontSize,foregroundColor,fontFamily'
    },
    {
        'text': "• 8 Contenidos Principales de Feed e Interacción (Carruseles, Placas, Video Reels y Stories)\n• Canales: Instagram | Facebook\n• Fuente de la Verdad: Google Sheets (Cal 11-26)",
        'style': {'bold': False, 'fontSize': {'magnitude': 11, 'unit': 'PT'}, 'foregroundColor': {'opaqueColor': {'rgbColor': {'red': 0.7, 'green': 0.78, 'blue': 0.9}}}, 'fontFamily': 'Roboto'},
        'fields': 'bold,fontSize,foregroundColor,fontFamily'
    }
]
requests.extend(build_styled_text_requests('cover_text_box', cover_segments))

def add_header(slide_id, title_text, category_text="RAPA | Noviembre 2026", drive_url=None):
    bg_id = f"bg_{slide_id}"
    header_id = f"header_{slide_id}"
    line_id = f"line_{slide_id}"
    
    header_segments = [
        {
            'text': category_text.upper() + "\n",
            'style': {'bold': True, 'fontSize': {'magnitude': 10, 'unit': 'PT'}, 'foregroundColor': {'opaqueColor': {'rgbColor': COLOR_ORANGE}}, 'fontFamily': 'Montserrat'},
            'fields': 'bold,fontSize,foregroundColor,fontFamily'
        },
        {
            'text': title_text,
            'style': {'bold': True, 'fontSize': {'magnitude': 16, 'unit': 'PT'}, 'foregroundColor': {'opaqueColor': {'rgbColor': COLOR_NAVY}}, 'fontFamily': 'Montserrat'},
            'fields': 'bold,fontSize,foregroundColor,fontFamily'
        }
    ]
    
    h_reqs = [
        {
            'createShape': {
                'objectId': bg_id,
                'shapeType': 'RECTANGLE',
                'elementProperties': {
                    'pageObjectId': slide_id,
                    'size': {'width': {'magnitude': 9144000, 'unit': 'EMU'}, 'height': {'magnitude': 5143500, 'unit': 'EMU'}},
                    'transform': {'scaleX': 1, 'scaleY': 1, 'translateX': 0, 'translateY': 0, 'unit': 'EMU'}
                }
            }
        },
        {
            'updateShapeProperties': {
                'objectId': bg_id,
                'shapeProperties': {
                    'shapeBackgroundFill': {'solidFill': {'color': {'rgbColor': COLOR_LIGHT_BG}}},
                    'outline': {'propertyState': 'NOT_RENDERED'}
                },
                'fields': 'shapeBackgroundFill,outline'
            }
        },
        {
            'createShape': {
                'objectId': header_id,
                'shapeType': 'TEXT_BOX',
                'elementProperties': {
                    'pageObjectId': slide_id,
                    'size': {'width': {'magnitude': 6200000, 'unit': 'EMU'}, 'height': {'magnitude': 600000, 'unit': 'EMU'}},
                    'transform': {'scaleX': 1, 'scaleY': 1, 'translateX': 372000, 'translateY': 180000, 'unit': 'EMU'}
                }
            }
        }
    ]
    h_reqs.extend(build_styled_text_requests(header_id, header_segments))
    
    if drive_url:
        btn_id = f"btn_{slide_id}"
        btn_w = 2000000
        btn_h = 360000
        btn_x = 6772000
        btn_y = 260000
        btn_text = "📁 Ver en Drive ↗"
        
        h_reqs.extend([
            {
                'createShape': {
                    'objectId': btn_id,
                    'shapeType': 'RECTANGLE',
                    'elementProperties': {
                        'pageObjectId': slide_id,
                        'size': {'width': {'magnitude': btn_w, 'unit': 'EMU'}, 'height': {'magnitude': btn_h, 'unit': 'EMU'}},
                        'transform': {'scaleX': 1, 'scaleY': 1, 'translateX': btn_x, 'translateY': btn_y, 'unit': 'EMU'}
                    }
                }
            },
            {
                'updateShapeProperties': {
                    'objectId': btn_id,
                    'shapeProperties': {
                        'shapeBackgroundFill': {'solidFill': {'color': {'rgbColor': COLOR_NAVY}}},
                        'outline': {'outlineFill': {'solidFill': {'color': {'rgbColor': COLOR_BORDER}}}, 'weight': {'magnitude': 10000, 'unit': 'EMU'}},
                        'contentAlignment': 'MIDDLE'
                    },
                    'fields': 'shapeBackgroundFill,outline,contentAlignment'
                }
            },
            {
                'insertText': {
                    'objectId': btn_id,
                    'text': btn_text
                }
            },
            {
                'updateParagraphStyle': {
                    'objectId': btn_id,
                    'style': {
                        'alignment': 'CENTER'
                    },
                    'fields': 'alignment'
                }
            },
            {
                'updateTextStyle': {
                    'objectId': btn_id,
                    'textRange': {
                        'type': 'ALL'
                    },
                    'style': {
                        'fontFamily': 'Montserrat',
                        'bold': True,
                        'fontSize': {'magnitude': 8.5, 'unit': 'PT'},
                        'foregroundColor': {'opaqueColor': {'rgbColor': COLOR_WHITE}},
                        'underline': False,
                        'link': {'url': drive_url}
                    },
                    'fields': 'fontFamily,bold,fontSize,foregroundColor,underline,link'
                }
            }
        ])

    h_reqs.extend([
        {
            'createShape': {
                'objectId': line_id,
                'shapeType': 'RECTANGLE',
                'elementProperties': {
                    'pageObjectId': slide_id,
                    'size': {'width': {'magnitude': 8400000, 'unit': 'EMU'}, 'height': {'magnitude': 20000, 'unit': 'EMU'}},
                    'transform': {'scaleX': 1, 'scaleY': 1, 'translateX': 372000, 'translateY': 800000, 'unit': 'EMU'}
                }
            }
        },
        {
            'updateShapeProperties': {
                'objectId': line_id,
                'shapeProperties': {
                    'shapeBackgroundFill': {'solidFill': {'color': {'rgbColor': COLOR_BORDER}}},
                    'outline': {'propertyState': 'NOT_RENDERED'}
                },
                'fields': 'shapeBackgroundFill,outline'
            }
        }
    ])
    return h_reqs

# ==============================================================================
# SLIDE 2: VISTA GENERAL (OVERVIEW)
# ==============================================================================
slide_2_id = "slide_overview"
requests.append({'createSlide': {'objectId': slide_2_id, 'insertionIndex': 1}})
requests.extend(add_header(slide_2_id, "VISTA GENERAL DEL CALENDARIO - NOVIEMBRE 2026", "PLANIFICACIÓN EDITORIAL"))

card_width = 1950000
card_height = 1750000
start_x = 372000
gap_x = 180000
gap_y = 180000
row1_y = 950000
row2_y = 950000 + card_height + gap_y

ordered_ids = ["01", "02", "03", "04", "05", "06", "07", "08"]

for idx, pid in enumerate(ordered_ids):
    p = pieces_by_id.get(pid, {})
    col = idx % 4
    row = idx // 4
    x = start_x + col * (card_width + gap_x)
    y = row1_y if row == 0 else row2_y
    
    card_id = f"ov_card_{pid}"
    title_id = f"ov_title_{pid}"
    
    is_in_progress = (pid == "07")
    c_bg = COLOR_YELLOW_BG if is_in_progress else COLOR_CARD_BG
    c_border = COLOR_YELLOW_BORDER if is_in_progress else COLOR_BORDER
    
    requests.extend([
        {
            'createShape': {
                'objectId': card_id,
                'shapeType': 'RECTANGLE',
                'elementProperties': {
                    'pageObjectId': slide_2_id,
                    'size': {'width': {'magnitude': card_width, 'unit': 'EMU'}, 'height': {'magnitude': card_height, 'unit': 'EMU'}},
                    'transform': {'scaleX': 1, 'scaleY': 1, 'translateX': x, 'translateY': y, 'unit': 'EMU'}
                }
            }
        },
        {
            'updateShapeProperties': {
                'objectId': card_id,
                'shapeProperties': {
                    'shapeBackgroundFill': {'solidFill': {'color': {'rgbColor': c_bg}}},
                    'outline': {'outlineFill': {'solidFill': {'color': {'rgbColor': c_border}}}, 'weight': {'magnitude': 10000, 'unit': 'EMU'}}
                },
                'fields': 'shapeBackgroundFill,outline'
            }
        },
        {
            'createShape': {
                'objectId': title_id,
                'shapeType': 'TEXT_BOX',
                'elementProperties': {
                    'pageObjectId': slide_2_id,
                    'size': {'width': {'magnitude': card_width - 160000, 'unit': 'EMU'}, 'height': {'magnitude': card_height - 160000, 'unit': 'EMU'}},
                    'transform': {'scaleX': 1, 'scaleY': 1, 'translateX': x + 80000, 'translateY': y + 80000, 'unit': 'EMU'}
                }
            }
        }
    ])
    
    badge_status = " ⏳ EN PROCESO" if is_in_progress else ""
    hook_short = p.get('Gancho (Hook)', '')
    if is_in_progress:
        hook_short = "[Pieza 07 en desarrollo / definición de arte y copy]"
    elif not hook_short or hook_short == '-':
        hook_short = p.get('Indicación Visual / Arte', '').split('\n')[0]
    if len(hook_short) > 65:
        hook_short = hook_short[:62] + '...'
    
    card_segments = [
        {
            'text': f"PIEZA {pid}  •  {p.get('Fecha Sugerida', '')}{badge_status}\n",
            'style': {'bold': True, 'fontSize': {'magnitude': 9, 'unit': 'PT'}, 'foregroundColor': {'opaqueColor': {'rgbColor': COLOR_ORANGE}}, 'fontFamily': 'Montserrat'},
            'fields': 'bold,fontSize,foregroundColor,fontFamily'
        },
        {
            'text': f"{p.get('Formato', '')}\n",
            'style': {'bold': True, 'fontSize': {'magnitude': 8, 'unit': 'PT'}, 'foregroundColor': {'opaqueColor': {'rgbColor': COLOR_NAVY}}, 'fontFamily': 'Montserrat'},
            'fields': 'bold,fontSize,foregroundColor,fontFamily'
        },
        {
            'text': f"{p.get('Pilar de Contenido', '')}\n\n",
            'style': {'bold': False, 'fontSize': {'magnitude': 8, 'unit': 'PT'}, 'foregroundColor': {'opaqueColor': {'rgbColor': COLOR_TEXT_MUTED}}, 'fontFamily': 'Roboto'},
            'fields': 'bold,fontSize,foregroundColor,fontFamily'
        },
        {
            'text': f"{hook_short}",
            'style': {'bold': False, 'fontSize': {'magnitude': 8, 'unit': 'PT'}, 'foregroundColor': {'opaqueColor': {'rgbColor': COLOR_TEXT_MAIN}}, 'fontFamily': 'Roboto'},
            'fields': 'bold,fontSize,foregroundColor,fontFamily'
        }
    ]
    requests.extend(build_styled_text_requests(title_id, card_segments))

# ==============================================================================
# SLIDES 3 A 10: DETALLE DE CADA PIEZA
# ==============================================================================
slide_idx = 2
for pid in ordered_ids:
    p = pieces_by_id.get(pid, {})
    s_id = f"slide_p_{pid}"
    requests.append({'createSlide': {'objectId': s_id, 'insertionIndex': slide_idx}})
    slide_idx += 1
    
    drive_raw = p.get('Link Recurso Drive', '')
    clean_url = None
    if drive_raw and drive_raw.strip() not in ['-', '']:
        cleaned = drive_raw.strip().lstrip('-').strip()
        if cleaned.startswith('http'):
            clean_url = cleaned
        else:
            clean_url = f"https://drive.google.com/open?id={cleaned}&usp=drive_fs"
            
    is_in_progress = (pid == "07")
    status_tag = " [EN PROCESO]" if is_in_progress else ""
    title_top = f"PIEZA {pid} ({p.get('Fecha Sugerida', '')}) - {p.get('Formato', '')}{status_tag}"
    requests.extend(add_header(s_id, title_top, f"RAPA | NOVIEMBRE 2026 • {p.get('Pilar de Contenido', '')}", drive_url=clean_url))
    
    imgs = image_urls.get(pid, [])
    
    # Columna Izquierda: Visual / Placeholder
    if is_in_progress or not imgs:
        box_w = 3450000
        box_h = 3450000
        box_x = 372000
        box_y = 950000
        box_id = f"box_prog_{pid}"
        txt_prog_id = f"txt_prog_{pid}"
        
        requests.extend([
            {
                'createShape': {
                    'objectId': box_id,
                    'shapeType': 'RECTANGLE',
                    'elementProperties': {
                        'pageObjectId': s_id,
                        'size': {'width': {'magnitude': box_w, 'unit': 'EMU'}, 'height': {'magnitude': box_h, 'unit': 'EMU'}},
                        'transform': {'scaleX': 1, 'scaleY': 1, 'translateX': box_x, 'translateY': box_y, 'unit': 'EMU'}
                    }
                }
            },
            {
                'updateShapeProperties': {
                    'objectId': box_id,
                    'shapeProperties': {
                        'shapeBackgroundFill': {'solidFill': {'color': {'rgbColor': COLOR_YELLOW_BG}}},
                        'outline': {'outlineFill': {'solidFill': {'color': {'rgbColor': COLOR_YELLOW_BORDER}}}, 'weight': {'magnitude': 15000, 'unit': 'EMU'}}
                    },
                    'fields': 'shapeBackgroundFill,outline'
                }
            },
            {
                'createShape': {
                    'objectId': txt_prog_id,
                    'shapeType': 'TEXT_BOX',
                    'elementProperties': {
                        'pageObjectId': s_id,
                        'size': {'width': {'magnitude': box_w - 400000, 'unit': 'EMU'}, 'height': {'magnitude': 1600000, 'unit': 'EMU'}},
                        'transform': {'scaleX': 1, 'scaleY': 1, 'translateX': box_x + 200000, 'translateY': box_y + 900000, 'unit': 'EMU'}
                    }
                }
            }
        ])
        
        prog_segments = [
            {
                'text': "⏳ PIEZA EN PROCESO DE PRODUCCIÓN\n\n",
                'style': {'bold': True, 'fontSize': {'magnitude': 14, 'unit': 'PT'}, 'foregroundColor': {'opaqueColor': {'rgbColor': COLOR_ORANGE}}, 'fontFamily': 'Montserrat'},
                'fields': 'bold,fontSize,foregroundColor,fontFamily'
            },
            {
                'text': "Esta pieza se encuentra actualmente en desarrollo y diseño.\nLos materiales y artes definitivos se actualizarán próximamente conforme a los nuevos lineamientos de simplificación.",
                'style': {'bold': False, 'fontSize': {'magnitude': 10, 'unit': 'PT'}, 'foregroundColor': {'opaqueColor': {'rgbColor': COLOR_TEXT_MAIN}}, 'fontFamily': 'Roboto'},
                'fields': 'bold,fontSize,foregroundColor,fontFamily'
            }
        ]
        requests.extend(build_styled_text_requests(txt_prog_id, prog_segments))
        
    elif len(imgs) == 2:
        # 2 Stories o 2 Slides de Carrusel
        # Si es Story (9:16 vertical): mostrar las 2 imágenes verticales
        is_vertical = ('story' in p.get('Formato', '').lower())
        if is_vertical:
            img_w = 1650000
            img_h = 2933333
            iy = 1200000
            for i_idx, img_url in enumerate(imgs):
                ix = 372000 + i_idx * (img_w + 150000)
                requests.append({
                    'createImage': {
                        'objectId': f"img_{pid}_{i_idx}",
                        'url': img_url,
                        'elementProperties': {
                            'pageObjectId': s_id,
                            'size': {'width': {'magnitude': img_w, 'unit': 'EMU'}, 'height': {'magnitude': img_h, 'unit': 'EMU'}},
                            'transform': {'scaleX': 1, 'scaleY': 1, 'translateX': ix, 'translateY': iy, 'unit': 'EMU'}
                        }
                    }
                })
        else:
            # Carrusel 2 slides cuadrados 1:1
            img_w = 1680000
            img_h = 1680000
            iy = 1800000
            for i_idx, img_url in enumerate(imgs):
                ix = 372000 + i_idx * (img_w + 120000)
                requests.append({
                    'createImage': {
                        'objectId': f"img_{pid}_{i_idx}",
                        'url': img_url,
                        'elementProperties': {
                            'pageObjectId': s_id,
                            'size': {'width': {'magnitude': img_w, 'unit': 'EMU'}, 'height': {'magnitude': img_h, 'unit': 'EMU'}},
                            'transform': {'scaleX': 1, 'scaleY': 1, 'translateX': ix, 'translateY': iy, 'unit': 'EMU'}
                        }
                    }
                })
    elif len(imgs) == 3:
        # Carrusel 3 slides (proporción 4:5 vertical / 1080x1350)
        img_w = 1100000
        img_h = 1375000
        iy = 2000000
        for i_idx, img_url in enumerate(imgs):
            ix = 372000 + i_idx * (img_w + 90000)
            requests.append({
                'createImage': {
                    'objectId': f"img_{pid}_{i_idx}",
                    'url': img_url,
                    'elementProperties': {
                        'pageObjectId': s_id,
                        'size': {'width': {'magnitude': img_w, 'unit': 'EMU'}, 'height': {'magnitude': img_h, 'unit': 'EMU'}},
                        'transform': {'scaleX': 1, 'scaleY': 1, 'translateX': ix, 'translateY': iy, 'unit': 'EMU'}
                    }
                }
            })
    elif len(imgs) == 1:
        # 1 imagen 1:1 o Reel Poster
        img_w = 3450000
        img_h = 3450000
        img_x = 372000
        img_y = 950000
        requests.append({
            'createImage': {
                'objectId': f"img_{pid}_0",
                'url': imgs[0],
                'elementProperties': {
                    'pageObjectId': s_id,
                    'size': {'width': {'magnitude': img_w, 'unit': 'EMU'}, 'height': {'magnitude': img_h, 'unit': 'EMU'}},
                    'transform': {'scaleX': 1, 'scaleY': 1, 'translateX': img_x, 'translateY': img_y, 'unit': 'EMU'}
                }
            }
        })
        
    # Columna Derecha: Card de Información Editorial
    card_r_id = f"card_r_{pid}"
    text_r_id = f"text_r_{pid}"
    rx = 4150000
    ry = 950000
    rw = 4620000
    rh = 3900000
    
    requests.extend([
        {
            'createShape': {
                'objectId': card_r_id,
                'shapeType': 'RECTANGLE',
                'elementProperties': {
                    'pageObjectId': s_id,
                    'size': {'width': {'magnitude': rw, 'unit': 'EMU'}, 'height': {'magnitude': rh, 'unit': 'EMU'}},
                    'transform': {'scaleX': 1, 'scaleY': 1, 'translateX': rx, 'translateY': ry, 'unit': 'EMU'}
                }
            }
        },
        {
            'updateShapeProperties': {
                'objectId': card_r_id,
                'shapeProperties': {
                    'shapeBackgroundFill': {'solidFill': {'color': {'rgbColor': COLOR_CARD_BG}}},
                    'outline': {'outlineFill': {'solidFill': {'color': {'rgbColor': COLOR_BORDER}}}, 'weight': {'magnitude': 10000, 'unit': 'EMU'}}
                },
                'fields': 'shapeBackgroundFill,outline'
            }
        },
        {
            'createShape': {
                'objectId': text_r_id,
                'shapeType': 'TEXT_BOX',
                'elementProperties': {
                    'pageObjectId': s_id,
                    'size': {'width': {'magnitude': rw - 240000, 'unit': 'EMU'}, 'height': {'magnitude': rh - 240000, 'unit': 'EMU'}},
                    'transform': {'scaleX': 1, 'scaleY': 1, 'translateX': rx + 120000, 'translateY': ry + 120000, 'unit': 'EMU'}
                }
            }
        }
    ])
    
    right_segments = [
        {
            'text': "ESTRATEGIA & DETALLES EDITORIALES\n",
            'style': {'bold': True, 'fontSize': {'magnitude': 10, 'unit': 'PT'}, 'foregroundColor': {'opaqueColor': {'rgbColor': COLOR_ORANGE}}, 'fontFamily': 'Montserrat'},
            'fields': 'bold,fontSize,foregroundColor,fontFamily'
        },
        {
            'text': f"• Canales: {p.get('Red Social', '')}  |  Pilar: {p.get('Pilar de Contenido', '')}\n\n",
            'style': {'bold': False, 'fontSize': {'magnitude': 9, 'unit': 'PT'}, 'foregroundColor': {'opaqueColor': {'rgbColor': COLOR_TEXT_MUTED}}, 'fontFamily': 'Roboto'},
            'fields': 'bold,fontSize,foregroundColor,fontFamily'
        }
    ]
    
    if is_in_progress:
        right_segments.extend([
            {
                'text': "⚠️ ESTADO: EN PROCESO DE PRODUCCIÓN\n",
                'style': {'bold': True, 'fontSize': {'magnitude': 10, 'unit': 'PT'}, 'foregroundColor': {'opaqueColor': {'rgbColor': COLOR_ORANGE}}, 'fontFamily': 'Montserrat'},
                'fields': 'bold,fontSize,foregroundColor,fontFamily'
            },
            {
                'text': "Esta pieza no fue cerrada aún. La propuesta preliminar se encuentra en ajuste bajo las nuevas directivas de máxima simplificación conceptual:\n\n",
                'style': {'bold': False, 'fontSize': {'magnitude': 8.5, 'unit': 'PT'}, 'foregroundColor': {'opaqueColor': {'rgbColor': COLOR_TEXT_MAIN}}, 'fontFamily': 'Roboto'},
                'fields': 'bold,fontSize,foregroundColor,fontFamily'
            },
            {
                'text': "🎨 GUÍA PRELIMINAR:\n",
                'style': {'bold': True, 'fontSize': {'magnitude': 9, 'unit': 'PT'}, 'foregroundColor': {'opaqueColor': {'rgbColor': COLOR_NAVY}}, 'fontFamily': 'Montserrat'},
                'fields': 'bold,fontSize,foregroundColor,fontFamily'
            },
            {
                'text': f"{p.get('Indicación Visual / Arte', '')}\n\n",
                'style': {'bold': False, 'fontSize': {'magnitude': 8, 'unit': 'PT'}, 'foregroundColor': {'opaqueColor': {'rgbColor': COLOR_TEXT_MUTED}}, 'fontFamily': 'Roboto'},
                'fields': 'bold,fontSize,foregroundColor,fontFamily'
            }
        ])
    elif p.get('Copy') in ['-', ''] or 'story' in p.get('Formato', '').lower():
        right_segments.extend([
            {
                'text': "🎨 ESTRUCTURA VISUAL & STICKERS INTERACTIVOS:\n",
                'style': {'bold': True, 'fontSize': {'magnitude': 9, 'unit': 'PT'}, 'foregroundColor': {'opaqueColor': {'rgbColor': COLOR_NAVY}}, 'fontFamily': 'Montserrat'},
                'fields': 'bold,fontSize,foregroundColor,fontFamily'
            },
            {
                'text': f"{p.get('Indicación Visual / Arte', '')}\n\n",
                'style': {'bold': False, 'fontSize': {'magnitude': 8, 'unit': 'PT'}, 'foregroundColor': {'opaqueColor': {'rgbColor': COLOR_TEXT_MAIN}}, 'fontFamily': 'Roboto'},
                'fields': 'bold,fontSize,foregroundColor,fontFamily'
            }
        ])
    else:
        if p.get('Gancho (Hook)') and p.get('Gancho (Hook)') != '-':
            right_segments.extend([
                {
                    'text': "🎯 GANCHO (HOOK / PRIMEROS SEGUNDOS):\n",
                    'style': {'bold': True, 'fontSize': {'magnitude': 9, 'unit': 'PT'}, 'foregroundColor': {'opaqueColor': {'rgbColor': COLOR_NAVY}}, 'fontFamily': 'Montserrat'},
                    'fields': 'bold,fontSize,foregroundColor,fontFamily'
                },
                {
                    'text': f"{p.get('Gancho (Hook)', '')}\n\n",
                    'style': {'bold': False, 'fontSize': {'magnitude': 8.5, 'unit': 'PT'}, 'foregroundColor': {'opaqueColor': {'rgbColor': COLOR_TEXT_MAIN}}, 'fontFamily': 'Roboto'},
                    'fields': 'bold,fontSize,foregroundColor,fontFamily'
                }
            ])
            
        right_segments.extend([
            {
                'text': "📝 COPYWRITING PERSUASIVO:\n",
                'style': {'bold': True, 'fontSize': {'magnitude': 9, 'unit': 'PT'}, 'foregroundColor': {'opaqueColor': {'rgbColor': COLOR_NAVY}}, 'fontFamily': 'Montserrat'},
                'fields': 'bold,fontSize,foregroundColor,fontFamily'
            },
            {
                'text': f"{p.get('Copy', '')}\n\n",
                'style': {'bold': False, 'fontSize': {'magnitude': 8, 'unit': 'PT'}, 'foregroundColor': {'opaqueColor': {'rgbColor': COLOR_TEXT_MAIN}}, 'fontFamily': 'Roboto'},
                'fields': 'bold,fontSize,foregroundColor,fontFamily'
            }
        ])
        
        if p.get('CTA') and p.get('CTA') != '-':
            right_segments.extend([
                {
                    'text': "👉 LLAMADO A LA ACCIÓN (CTA):\n",
                    'style': {'bold': True, 'fontSize': {'magnitude': 9, 'unit': 'PT'}, 'foregroundColor': {'opaqueColor': {'rgbColor': COLOR_NAVY}}, 'fontFamily': 'Montserrat'},
                    'fields': 'bold,fontSize,foregroundColor,fontFamily'
                },
                {
                    'text': f"{p.get('CTA', '')}\n\n",
                    'style': {'bold': False, 'fontSize': {'magnitude': 8, 'unit': 'PT'}, 'foregroundColor': {'opaqueColor': {'rgbColor': COLOR_TEXT_MAIN}}, 'fontFamily': 'Roboto'},
                    'fields': 'bold,fontSize,foregroundColor,fontFamily'
                }
            ])
            
        if p.get('Hashtags') and p.get('Hashtags') != '-':
            right_segments.extend([
                {
                    'text': f"🏷️ {p.get('Hashtags', '')}",
                    'style': {'bold': False, 'fontSize': {'magnitude': 7.5, 'unit': 'PT'}, 'foregroundColor': {'opaqueColor': {'rgbColor': COLOR_BLUE}}, 'fontFamily': 'Roboto'},
                    'fields': 'bold,fontSize,foregroundColor,fontFamily'
                }
            ])
            
    requests.extend(build_styled_text_requests(text_r_id, right_segments))

print(f"Enviando {len(requests)} operaciones a Google Slides API...")

chunk_size = 50
for i in range(0, len(requests), chunk_size):
    chunk = requests[i:i + chunk_size]
    slides_service.presentations().batchUpdate(presentationId=pres_id, body={'requests': chunk}).execute()
    print(f"Lote {i//chunk_size + 1}/{(len(requests)-1)//chunk_size + 1} completado.")
    time.sleep(0.5)

print("\n" + "="*60)
print(f"✅ ¡PRESENTACIÓN DE NOVIEMBRE GENERADA CON ÉXITO!")
print(f"🔗 URL: https://docs.google.com/presentation/d/{pres_id}/edit")
print("="*60)

