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

def ensure_public(file_id):
    try:
        drive_service.permissions().create(fileId=file_id, body={'role': 'reader', 'type': 'anyone'}).execute()
    except Exception:
        pass
    return f'https://lh3.googleusercontent.com/d/{file_id}'

# 1. Leer datos de Google Sheets
sh = gc.open_by_key('1XkuJwNVpZRcFDW6y9dosFNb1gtfqgPOYv131cTIC4G4')
ws10 = sh.worksheet('Cal 10-26')
all_rows = ws10.get_all_values()
header = all_rows[0]

pieces_by_id = {}
for r in all_rows[1:]:
    p = dict(zip(header, r))
    pid = p.get('ID', '').strip()
    if pid:
        pieces_by_id[pid] = p

print(f"Leídas {len(pieces_by_id)} piezas desde Cal 10-26.")

# 2. Mapeo de assets visuales identificados en Google Drive
assets_map = {
    "01": ["1w_T_h7YGVfy7b_QPY1nBPJwTx1SlwBMi"], # v002 Radiadores de agua
    "02": ["1AEtjBtDRZQ7ymZEw_OS36JSVgsDVA9Xd"], # v002 Poster del Reel de Atención / Servicio
    "03": ["1n1WO42azZB3DN-G13VVtCTVKlBPBkcur"], # v002 Story 9:16 Código de pieza
    "04": [
        "1etIfMBzCLDabGboEtsUOJIM90awHOAyg",
        "1WzL0oWSFUiboiu5t_nHUJxugFD4-QMO1",
        "1zyu3gv64nXp-A2BF-fW5XzMOU8-P90ap"
    ], # Carrusel 3 slides
    "05": ["1Cbaxx5HNzUrhuDgRJ3bC9TvqObNXi-FX"], # v002 Placa técnica Sistemas de refrigeración
    "06": ["1hGMka-_AZKcOpMPouQDGKPUuuVY0LfMN"], # Story 9:16 Mito o Realidad
    "07": [
        "1ZZ2WyFflmOd-I4RFp4onR8ASnQZoecyQ",
        "1sSH5T5ACBrkE_T7gsxgmcY8XPJB1pau_",
        "18QTKE41459wPCOytY8uV3TzbTShgyvsT"
    ], # v002 Carrusel 3 slides Octubre en ruta
    "08": ["1vrU7-i6iAL6uFH84QQE1w6nzkH2-Ia9D"]  # Poster del Reel de Embragues
}

print("Asegurando permisos públicos en assets...")
image_urls = {}
for k, ids in assets_map.items():
    image_urls[k] = [ensure_public(i) for i in ids]
print("Assets verificados y URLs preparadas.")

# 3. Carpeta 2026-10 en Drive
res = drive_service.files().list(
    q=f"'{RAPA_FOLDER_ID}' in parents and name='2026-10' and mimeType='application/vnd.google-apps.folder' and trashed=false",
    fields='files(id, name)'
).execute()
oct_folders = res.get('files', [])
if oct_folders:
    oct_folder_id = oct_folders[0]['id']
else:
    folder_metadata = {
        'name': '2026-10',
        'mimeType': 'application/vnd.google-apps.folder',
        'parents': [RAPA_FOLDER_ID]
    }
    folder = drive_service.files().create(body=folder_metadata, fields='id').execute()
    oct_folder_id = folder.get('id')

print(f"Carpeta '2026-10': ID {oct_folder_id}")

# 4. Crear o limpiar Presentación
pres_title = "RAPA - Calendario Octubre 2026 RRSS"
pres_res = drive_service.files().list(
    q=f"'{oct_folder_id}' in parents and name='{pres_title}' and mimeType='application/vnd.google-apps.presentation' and trashed=false",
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
        addParents=oct_folder_id,
        removeParents=prev_parents,
        fields='id, parents'
    ).execute()
    print(f"Nueva presentación creada: {pres_id}")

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
COLOR_DARK_BOX = {'red': 0.08, 'green': 0.12, 'blue': 0.18}  # #141F2E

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
        'text': "CALENDARIO EDITORIAL - OCTUBRE 2026\n",
        'style': {'bold': True, 'fontSize': {'magnitude': 24, 'unit': 'PT'}, 'foregroundColor': {'opaqueColor': {'rgbColor': COLOR_WHITE}}, 'fontFamily': 'Montserrat'},
        'fields': 'bold,fontSize,foregroundColor,fontFamily'
    },
    {
        'text': "Propuesta Integral de Contenidos y Producción Audiovisual para Redes Sociales\n\n",
        'style': {'bold': False, 'fontSize': {'magnitude': 14, 'unit': 'PT'}, 'foregroundColor': {'opaqueColor': {'rgbColor': {'red': 0.8, 'green': 0.88, 'blue': 1.0}}}, 'fontFamily': 'Roboto'},
        'fields': 'bold,fontSize,foregroundColor,fontFamily'
    },
    {
        'text': "• 8 Contenidos Principales de Feed (Carruseles Técnicos, Placas Estáticas y Video Reels)\n• 2 Stories Estratégicas de Interacción y Cotización Directa por WhatsApp\n• Canales: Instagram | Facebook",
        'style': {'bold': False, 'fontSize': {'magnitude': 11, 'unit': 'PT'}, 'foregroundColor': {'opaqueColor': {'rgbColor': {'red': 0.7, 'green': 0.78, 'blue': 0.9}}}, 'fontFamily': 'Roboto'},
        'fields': 'bold,fontSize,foregroundColor,fontFamily'
    }
]
requests.extend(build_styled_text_requests('cover_text_box', cover_segments))

def add_header(slide_id, title_text, category_text="RAPA | Octubre 2026", drive_url=None):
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
            'style': {'bold': True, 'fontSize': {'magnitude': 15, 'unit': 'PT'}, 'foregroundColor': {'opaqueColor': {'rgbColor': COLOR_NAVY}}, 'fontFamily': 'Montserrat'},
            'fields': 'bold,fontSize,foregroundColor,fontFamily'
        }
    ]
    
    tb_width = 6200000 if drive_url else 8400000
    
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
                    'size': {'width': {'magnitude': tb_width, 'unit': 'EMU'}, 'height': {'magnitude': 650000, 'unit': 'EMU'}},
                    'transform': {'scaleX': 1, 'scaleY': 1, 'translateX': 372000, 'translateY': 180000, 'unit': 'EMU'}
                }
            }
        }
    ]
    h_reqs.extend(build_styled_text_requests(header_id, header_segments))
    
    if drive_url:
        btn_id = f"btn_drv_{slide_id}"
        btn_w = 2000000
        btn_h = 420000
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
requests.extend(add_header(slide_2_id, "VISTA GENERAL DEL FEED - OCTUBRE 2026", "PLANIFICACIÓN EDITORIAL"))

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
                    'shapeBackgroundFill': {'solidFill': {'color': {'rgbColor': COLOR_CARD_BG}}},
                    'outline': {'outlineFill': {'solidFill': {'color': {'rgbColor': COLOR_BORDER}}}, 'weight': {'magnitude': 10000, 'unit': 'EMU'}}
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
    
    hook_short = p.get('Gancho (Hook)', '')
    if len(hook_short) > 65:
        hook_short = hook_short[:62] + '...'
    
    card_segments = [
        {
            'text': f"PIEZA {pid}  •  {p.get('Fecha Sugerida', '')}\n",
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
            
    title_top = f"PIEZA {pid} ({p.get('Fecha Sugerida', '')}) - {p.get('Formato', '')}"
    requests.extend(add_header(s_id, title_top, f"RAPA | OCTUBRE 2026 • {p.get('Pilar de Contenido', '')}", drive_url=clean_url))
    
    imgs = image_urls.get(pid, [])
    
    # 1. Columna Izquierda: Gráfica / Asset
    if p.get('Formato') == 'Story (1 Placa)' or pid in ['03', '06']:
        # Formato vertical 9:16 centrado
        img_w = 2000000
        img_h = 3555555
        img_x = 372000 + (3500000 - img_w) // 2
        img_y = 950000
        if imgs:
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
    elif len(imgs) == 3:
        # Carrusel 3 slides horizontal
        img_w = 1100000
        img_h = 1100000
        for i_idx, img_url in enumerate(imgs):
            ix = 372000 + i_idx * (img_w + 90000)
            iy = 1900000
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
        # 1 imagen 1:1 o Video Poster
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
    
    # 2. Columna Derecha: Card de Información Editorial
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
        },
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
    ]
    
    # Si es Story, mostramos el detalle de Arte; si es Feed/Reel, mostramos Copy y CTA
    if p.get('Formato') == 'Story (1 Placa)' or p.get('Copy') in ['-', '']:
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

# ==============================================================================
# SLIDE 11: ESTRATEGIA DE STORIES
# ==============================================================================
slide_stories_id = "slide_stories_summary"
requests.append({'createSlide': {'objectId': slide_stories_id, 'insertionIndex': 10}})
requests.extend(add_header(slide_stories_id, "ESTRATEGIA DE STORIES - OCTUBRE 2026", "INTERACCIÓN & CONVERSIÓN RÁPIDA"))

story_card_w = 4050000
story_card_h = 3600000
story_y = 950000

for s_idx, spid in enumerate(["03", "06"]):
    sp = pieces_by_id.get(spid, {})
    sx = 372000 + s_idx * (story_card_w + 300000)
    scard_id = f"st_card_{spid}"
    stext_id = f"st_text_{spid}"
    
    requests.extend([
        {
            'createShape': {
                'objectId': scard_id,
                'shapeType': 'RECTANGLE',
                'elementProperties': {
                    'pageObjectId': slide_stories_id,
                    'size': {'width': {'magnitude': story_card_w, 'unit': 'EMU'}, 'height': {'magnitude': story_card_h, 'unit': 'EMU'}},
                    'transform': {'scaleX': 1, 'scaleY': 1, 'translateX': sx, 'translateY': story_y, 'unit': 'EMU'}
                }
            }
        },
        {
            'updateShapeProperties': {
                'objectId': scard_id,
                'shapeProperties': {
                    'shapeBackgroundFill': {'solidFill': {'color': {'rgbColor': COLOR_CARD_BG}}},
                    'outline': {'outlineFill': {'solidFill': {'color': {'rgbColor': COLOR_BORDER}}}, 'weight': {'magnitude': 10000, 'unit': 'EMU'}}
                },
                'fields': 'shapeBackgroundFill,outline'
            }
        },
        {
            'createShape': {
                'objectId': stext_id,
                'shapeType': 'TEXT_BOX',
                'elementProperties': {
                    'pageObjectId': slide_stories_id,
                    'size': {'width': {'magnitude': story_card_w - 240000, 'unit': 'EMU'}, 'height': {'magnitude': story_card_h - 240000, 'unit': 'EMU'}},
                    'transform': {'scaleX': 1, 'scaleY': 1, 'translateX': sx + 120000, 'translateY': story_y + 120000, 'unit': 'EMU'}
                }
            }
        }
    ])
    
    st_segments = [
        {
            'text': f"STORY {spid}  •  {sp.get('Fecha Sugerida', '')}\n",
            'style': {'bold': True, 'fontSize': {'magnitude': 11, 'unit': 'PT'}, 'foregroundColor': {'opaqueColor': {'rgbColor': COLOR_ORANGE}}, 'fontFamily': 'Montserrat'},
            'fields': 'bold,fontSize,foregroundColor,fontFamily'
        },
        {
            'text': f"Eje: {sp.get('Pilar de Contenido', '')}\n\n",
            'style': {'bold': True, 'fontSize': {'magnitude': 10, 'unit': 'PT'}, 'foregroundColor': {'opaqueColor': {'rgbColor': COLOR_NAVY}}, 'fontFamily': 'Montserrat'},
            'fields': 'bold,fontSize,foregroundColor,fontFamily'
        },
        {
            'text': "🎯 Objetivo & Gancho:\n",
            'style': {'bold': True, 'fontSize': {'magnitude': 9, 'unit': 'PT'}, 'foregroundColor': {'opaqueColor': {'rgbColor': COLOR_NAVY}}, 'fontFamily': 'Montserrat'},
            'fields': 'bold,fontSize,foregroundColor,fontFamily'
        },
        {
            'text': f"{sp.get('Gancho (Hook)', '')}\n\n",
            'style': {'bold': False, 'fontSize': {'magnitude': 8.5, 'unit': 'PT'}, 'foregroundColor': {'opaqueColor': {'rgbColor': COLOR_TEXT_MAIN}}, 'fontFamily': 'Roboto'},
            'fields': 'bold,fontSize,foregroundColor,fontFamily'
        },
        {
            'text': "📱 Dinámica Visual & Stickers:\n",
            'style': {'bold': True, 'fontSize': {'magnitude': 9, 'unit': 'PT'}, 'foregroundColor': {'opaqueColor': {'rgbColor': COLOR_NAVY}}, 'fontFamily': 'Montserrat'},
            'fields': 'bold,fontSize,foregroundColor,fontFamily'
        },
        {
            'text': f"{sp.get('Indicación Visual / Arte', '')}\n\n",
            'style': {'bold': False, 'fontSize': {'magnitude': 8, 'unit': 'PT'}, 'foregroundColor': {'opaqueColor': {'rgbColor': COLOR_TEXT_MAIN}}, 'fontFamily': 'Roboto'},
            'fields': 'bold,fontSize,foregroundColor,fontFamily'
        },
        {
            'text': f"👉 CTA: {sp.get('CTA', '')}",
            'style': {'bold': True, 'fontSize': {'magnitude': 8.5, 'unit': 'PT'}, 'foregroundColor': {'opaqueColor': {'rgbColor': COLOR_BLUE}}, 'fontFamily': 'Roboto'},
            'fields': 'bold,fontSize,foregroundColor,fontFamily'
        }
    ]
    requests.extend(build_styled_text_requests(stext_id, st_segments))

print(f"Enviando {len(requests)} operaciones a Google Slides API...")

# Ejecutar por lotes para evitar límites de tamaño de payload
chunk_size = 50
for i in range(0, len(requests), chunk_size):
    chunk = requests[i:i + chunk_size]
    slides_service.presentations().batchUpdate(presentationId=pres_id, body={'requests': chunk}).execute()
    print(f"Lote {i//chunk_size + 1}/{(len(requests)-1)//chunk_size + 1} completado.")
    time.sleep(0.5)

print("\n" + "="*60)
print(f"✅ ¡PRESENTACIÓN GENERADA CON ÉXITO!")
print(f"🔗 URL: https://docs.google.com/presentation/d/{pres_id}/edit")
print("="*60)
