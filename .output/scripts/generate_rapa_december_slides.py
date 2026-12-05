import os
import sys
import time
sys.stdout.reconfigure(encoding='utf-8')
from googleapiclient.discovery import build
from auth_google import get_google_credentials
from config import load_client_profile

creds = get_google_credentials()
drive_service = build('drive', 'v3', credentials=creds)
slides_service = build('slides', 'v1', credentials=creds)
sheets_service = build('sheets', 'v4', credentials=creds)

# Leer IDs del cliente directamente desde .output/Clientes/Rapa.md (compartido en Git)
rapa_profile = load_client_profile('Rapa')
SPREADSHEET_ID = rapa_profile['spreadsheet_id']
RAPA_FOLDER_ID = rapa_profile['drive_folder_id']

PERIOD_NAME = '2026-12'
_period_res = drive_service.files().list(
    q=f"'{RAPA_FOLDER_ID}' in parents and name='{PERIOD_NAME}' and mimeType='application/vnd.google-apps.folder' and trashed=false",
    fields='files(id, name)'
).execute().get('files', [])
if not _period_res:
    raise RuntimeError(f"No se encontró la carpeta '{PERIOD_NAME}' dentro de Rapa ({RAPA_FOLDER_ID}).")
DEC_FOLDER_ID = _period_res[0]['id']

def ensure_public(file_id):
    try:
        drive_service.permissions().create(fileId=file_id, body={'role': 'reader', 'type': 'anyone'}).execute()
    except Exception:
        pass
    return f'https://lh3.googleusercontent.com/d/{file_id}'

# 1. Leer Cal 12-26
res = sheets_service.spreadsheets().values().get(
    spreadsheetId=SPREADSHEET_ID,
    range='Cal 12-26!A1:P20'
).execute()
all_rows = res.get('values', [])
header = all_rows[0]

pieces_by_id = {}
for r in all_rows[1:]:
    padded = r + [''] * (len(header) - len(r))
    p = dict(zip(header, padded))
    pid = p.get('ID', '').strip()
    if pid:
        pieces_by_id[pid] = p

print(f"Leídas {len(pieces_by_id)} piezas desde Cal 12-26.")

# 2. Mapeo de assets visuales en Drive (2026-12) - Priorizando _demo para Stories y poster para Reels
assets_map = {
    "1": ["1jUtYQ2HOQLfx2RPKRs2vCBTUpIQUtxyq"], # Horarios feriado y fiestas v002
    "2": [
        "1EL7EA2uTkYb193SBXO9W3C1AL1phySfk",
        "1AbUT9S-u3q2GJmEj1HLIqPhkM0Y-H0qP",
        "12uvf5Jsy-oW2VcSzJ98By3n86KHsLP3g"
    ], # _demo_v001_01..03
    "3": [
        "18k0f5LZG-OMbsiOD_tDn5IBy-KLqHLGs",
        "1wwboSohxHrJFJRzsrqCql6jSQ5rlEfuL",
        "1ghOxeVXeSALX0REt4OKWtdXh9tXLdk6M"
    ], # Carrusel 3 slides
    "4": ["1f2GhMCuRRtDqMBrhNgTl63r4vchkLn_L"], # Poster Reel Día del Camionero
    "5": ["1WldlTCTrNdns2lrplfFLtGb-K8gP9a6t"], # _demo_v001 Story preguntas
    "6": [], # Esperando videos de Hugo
    "7": ["1mLscE-lgboM4RBYdHspyagQtAXxsF3dG"], # Placa Navidad
    "8": [], # Esperando material compilado / placa corporativa
    "9": ["1aY0ireQN-UGo3H0ygqE5biMvRuyAipUw"]  # Horarios feriado y fiestas v001 (intercalada entre 5 y 6)
}

pending_info_ids = {"6", "8"}

print("Asegurando permisos públicos en assets...")
image_urls = {}
for k, ids in assets_map.items():
    image_urls[k] = [ensure_public(i) for i in ids]
print("Assets verificados y URLs preparadas.")

# 3. Crear o actualizar Presentación en Rapa/2026-12/
pres_title = "RAPA - Calendario Diciembre 2026 RRSS"
pres_res = drive_service.files().list(
    q=f"'{DEC_FOLDER_ID}' in parents and name='{pres_title}' and mimeType='application/vnd.google-apps.presentation' and trashed=false",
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
    file_meta = drive_service.files().get(fileId=pres_id, fields='parents').execute()
    prev_parents = ",".join(file_meta.get('parents', []))
    drive_service.files().update(
        fileId=pres_id,
        addParents=DEC_FOLDER_ID,
        removeParents=prev_parents,
        fields='id, parents'
    ).execute()
    print(f"Nueva presentación creada: {pres_id}")

try:
    drive_service.permissions().create(fileId=pres_id, body={'role': 'reader', 'type': 'anyone'}).execute()
except Exception:
    pass

pres = slides_service.presentations().get(presentationId=pres_id).execute()
first_slide_id = pres['slides'][0]['objectId']

# Constantes de diseño institucional RAPA
COLOR_NAVY = {'red': 0.04, 'green': 0.10, 'blue': 0.20}       # #0A1931
COLOR_BLUE = {'red': 0.00, 'green': 0.35, 'blue': 0.65}       # #005A9C
COLOR_LIGHT_BG = {'red': 0.96, 'green': 0.97, 'blue': 0.98}   # #F4F7FA
COLOR_CARD_BG = {'red': 0.98, 'green': 0.99, 'blue': 1.00}    # #FAFCFF
COLOR_BORDER = {'red': 0.85, 'green': 0.88, 'blue': 0.92}     # #D9E1EB
COLOR_TEXT_MAIN = {'red': 0.10, 'green': 0.15, 'blue': 0.25}  # #1A2640
COLOR_TEXT_MUTED = {'red': 0.35, 'green': 0.40, 'blue': 0.48} # #5A667A
COLOR_ORANGE = {'red': 0.95, 'green': 0.40, 'blue': 0.10}     # #F26522
COLOR_WHITE = {'red': 1.0, 'green': 1.0, 'blue': 1.0}
COLOR_YELLOW_BG = {'red': 1.0, 'green': 0.96, 'blue': 0.88}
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
        'text': "RAPA SACIF  •  VERSIÓN PRELIMINAR\n",
        'style': {'bold': True, 'fontSize': {'magnitude': 16, 'unit': 'PT'}, 'foregroundColor': {'opaqueColor': {'rgbColor': COLOR_ORANGE}}, 'fontFamily': 'Montserrat'},
        'fields': 'bold,fontSize,foregroundColor,fontFamily'
    },
    {
        'text': "CALENDARIO EDITORIAL - DICIEMBRE 2026\n",
        'style': {'bold': True, 'fontSize': {'magnitude': 24, 'unit': 'PT'}, 'foregroundColor': {'opaqueColor': {'rgbColor': COLOR_WHITE}}, 'fontFamily': 'Montserrat'},
        'fields': 'bold,fontSize,foregroundColor,fontFamily'
    },
    {
        'text': "Propuesta Integral de Contenidos y Producción Audiovisual para Redes Sociales\n\n",
        'style': {'bold': False, 'fontSize': {'magnitude': 14, 'unit': 'PT'}, 'foregroundColor': {'opaqueColor': {'rgbColor': {'red': 0.8, 'green': 0.88, 'blue': 1.0}}}, 'fontFamily': 'Roboto'},
        'fields': 'bold,fontSize,foregroundColor,fontFamily'
    },
    {
        'text': "• 8 Contenidos de Feed e Interacción (Carrusel, Placa, Video Reels y Stories)\n• Canales: Instagram | Facebook\n• Estado: Versión preliminar (pendiente info/material del cliente en piezas 01, 06 y 08)\n• Fuente de la Verdad: Google Sheets (Cal 12-26)",
        'style': {'bold': False, 'fontSize': {'magnitude': 11, 'unit': 'PT'}, 'foregroundColor': {'opaqueColor': {'rgbColor': {'red': 0.7, 'green': 0.78, 'blue': 0.9}}}, 'fontFamily': 'Roboto'},
        'fields': 'bold,fontSize,foregroundColor,fontFamily'
    }
]
requests.extend(build_styled_text_requests('cover_text_box', cover_segments))

def add_header(slide_id, title_text, category_text="RAPA | Diciembre 2026", drive_url=None):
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
            'style': {'bold': True, 'fontSize': {'magnitude': 15.5, 'unit': 'PT'}, 'foregroundColor': {'opaqueColor': {'rgbColor': COLOR_NAVY}}, 'fontFamily': 'Montserrat'},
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
        h_reqs.extend([
            {
                'createShape': {
                    'objectId': btn_id,
                    'shapeType': 'RECTANGLE',
                    'elementProperties': {
                        'pageObjectId': slide_id,
                        'size': {'width': {'magnitude': 2000000, 'unit': 'EMU'}, 'height': {'magnitude': 360000, 'unit': 'EMU'}},
                        'transform': {'scaleX': 1, 'scaleY': 1, 'translateX': 6772000, 'translateY': 260000, 'unit': 'EMU'}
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
            {'insertText': {'objectId': btn_id, 'text': "📁 Ver en Drive ↗"}},
            {
                'updateParagraphStyle': {
                    'objectId': btn_id,
                    'style': {'alignment': 'CENTER'},
                    'fields': 'alignment'
                }
            },
            {
                'updateTextStyle': {
                    'objectId': btn_id,
                    'textRange': {'type': 'ALL'},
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
requests.extend(add_header(slide_2_id, "VISTA GENERAL DEL CALENDARIO - DICIEMBRE 2026 (PRELIMINAR)", "PLANIFICACIÓN EDITORIAL"))

card_width = 1950000
card_height = 1750000
start_x = 372000
gap_x = 180000
gap_y = 180000
row1_y = 950000
row2_y = 950000 + card_height + gap_y

ordered_ids = ["1", "2", "3", "4", "5", "9", "6", "7", "8"]

pending_notes = {
    "6": "Pendiente videos grabados por Hugo (depósito a salida).",
    "8": "Pendiente fotos/videos del año (o placa corporativa)."
}

card_width = 1560000
gap_x = 150000

for idx, pid in enumerate(ordered_ids):
    p = pieces_by_id.get(pid, {})
    pid_label = pid.zfill(2)
    col = idx % 5
    row = idx // 5
    x = start_x + col * (card_width + gap_x)
    y = row1_y if row == 0 else row2_y

    card_id = f"ov_card_{pid_label}"
    title_id = f"ov_title_{pid_label}"

    is_pending = (pid in pending_info_ids)
    c_bg = COLOR_YELLOW_BG if is_pending else COLOR_CARD_BG
    c_border = COLOR_YELLOW_BORDER if is_pending else COLOR_BORDER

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

    badge_status = " ⏳ PENDIENTE" if is_pending else ""
    hook_short = p.get('Gancho (Hook)', '')
    if is_pending:
        hook_short = pending_notes[pid]
    elif not hook_short or hook_short == '-':
        lines = [ln.strip() for ln in p.get('Indicación Visual / Arte', '').split('\n') if ln.strip()]
        hook_short = next((ln for ln in lines if ln.lower().startswith('título:')), lines[0] if lines else '')
    if len(hook_short) > 72:
        hook_short = hook_short[:69] + '...'

    card_segments = [
        {
            'text': f"PIEZA {pid_label}  •  {p.get('Fecha Sugerida', '')}{badge_status}\n",
            'style': {'bold': True, 'fontSize': {'magnitude': 8.5, 'unit': 'PT'}, 'foregroundColor': {'opaqueColor': {'rgbColor': COLOR_ORANGE}}, 'fontFamily': 'Montserrat'},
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
    pid_label = pid.zfill(2)
    s_id = f"slide_p_{pid_label}"
    requests.append({'createSlide': {'objectId': s_id, 'insertionIndex': slide_idx}})
    slide_idx += 1

    drive_raw = p.get('Link Recurso Drive', '')
    clean_url = None
    if drive_raw and drive_raw.strip() not in ['-', '']:
        cleaned = drive_raw.strip().lstrip('-').strip()
        clean_url = cleaned if cleaned.startswith('http') else f"https://drive.google.com/open?id={cleaned}&usp=drive_fs"

    is_pending = (pid in pending_info_ids)
    status_tag = " [PENDIENTE INFO]" if is_pending else ""
    title_top = f"PIEZA {pid_label} ({p.get('Fecha Sugerida', '')}) - {p.get('Formato', '')}{status_tag}"
    requests.extend(add_header(s_id, title_top, f"RAPA | DICIEMBRE 2026 • {p.get('Pilar de Contenido', '')}", drive_url=clean_url))

    imgs = image_urls.get(pid, [])
    is_vertical = ('story' in p.get('Formato', '').lower())

    # Columna Izquierda: Visual / Placeholder
    if not imgs:
        box_w, box_h, box_x, box_y = 3450000, 3450000, 372000, 950000
        box_id = f"box_prog_{pid_label}"
        txt_prog_id = f"txt_prog_{pid_label}"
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
                        'size': {'width': {'magnitude': box_w - 400000, 'unit': 'EMU'}, 'height': {'magnitude': 1800000, 'unit': 'EMU'}},
                        'transform': {'scaleX': 1, 'scaleY': 1, 'translateX': box_x + 200000, 'translateY': box_y + 850000, 'unit': 'EMU'}
                    }
                }
            }
        ])
        prog_segments = [
            {
                'text': "⏳ ESPERANDO MATERIAL DEL CLIENTE\n\n",
                'style': {'bold': True, 'fontSize': {'magnitude': 13, 'unit': 'PT'}, 'foregroundColor': {'opaqueColor': {'rgbColor': COLOR_ORANGE}}, 'fontFamily': 'Montserrat'},
                'fields': 'bold,fontSize,foregroundColor,fontFamily'
            },
            {
                'text': f"{pending_notes.get(pid, 'Pieza pendiente de material o definición.')}\n\nUna vez recibido el material, se actualizará la pieza definitiva en esta presentación.",
                'style': {'bold': False, 'fontSize': {'magnitude': 10, 'unit': 'PT'}, 'foregroundColor': {'opaqueColor': {'rgbColor': COLOR_TEXT_MAIN}}, 'fontFamily': 'Roboto'},
                'fields': 'bold,fontSize,foregroundColor,fontFamily'
            }
        ]
        requests.extend(build_styled_text_requests(txt_prog_id, prog_segments))
    elif len(imgs) == 3 and is_vertical:
        # 3 Stories verticales 9:16
        img_w = 1100000
        img_h = 1955555
        iy = 1550000
        for i_idx, img_url in enumerate(imgs):
            ix = 372000 + i_idx * (img_w + 80000)
            requests.append({
                'createImage': {
                    'objectId': f"img_{pid_label}_{i_idx}",
                    'url': img_url,
                    'elementProperties': {
                        'pageObjectId': s_id,
                        'size': {'width': {'magnitude': img_w, 'unit': 'EMU'}, 'height': {'magnitude': img_h, 'unit': 'EMU'}},
                        'transform': {'scaleX': 1, 'scaleY': 1, 'translateX': ix, 'translateY': iy, 'unit': 'EMU'}
                    }
                }
            })
    elif len(imgs) == 3:
        # Carrusel 3 slides 4:5
        img_w = 1100000
        img_h = 1375000
        iy = 1900000
        for i_idx, img_url in enumerate(imgs):
            ix = 372000 + i_idx * (img_w + 80000)
            requests.append({
                'createImage': {
                    'objectId': f"img_{pid_label}_{i_idx}",
                    'url': img_url,
                    'elementProperties': {
                        'pageObjectId': s_id,
                        'size': {'width': {'magnitude': img_w, 'unit': 'EMU'}, 'height': {'magnitude': img_h, 'unit': 'EMU'}},
                        'transform': {'scaleX': 1, 'scaleY': 1, 'translateX': ix, 'translateY': iy, 'unit': 'EMU'}
                    }
                }
            })
    elif len(imgs) == 1 and is_vertical:
        # 1 Story vertical 9:16 centrada en columna izquierda
        img_w = 2025000
        img_h = 3600000
        img_x = 1085000
        img_y = 950000
        requests.append({
            'createImage': {
                'objectId': f"img_{pid_label}_0",
                'url': imgs[0],
                'elementProperties': {
                    'pageObjectId': s_id,
                    'size': {'width': {'magnitude': img_w, 'unit': 'EMU'}, 'height': {'magnitude': img_h, 'unit': 'EMU'}},
                    'transform': {'scaleX': 1, 'scaleY': 1, 'translateX': img_x, 'translateY': img_y, 'unit': 'EMU'}
                }
            }
        })
    else:
        # 1 imagen cuadrada o Reel Poster (4:5 / 9:16 / 1:1)
        is_reel = ('reel' in p.get('Formato', '').lower())
        if is_reel:
            img_w, img_h, img_x, img_y = 2025000, 3600000, 1085000, 950000
        else:
            img_w, img_h, img_x, img_y = 3450000, 3450000, 372000, 950000
        requests.append({
            'createImage': {
                'objectId': f"img_{pid_label}_0",
                'url': imgs[0],
                'elementProperties': {
                    'pageObjectId': s_id,
                    'size': {'width': {'magnitude': img_w, 'unit': 'EMU'}, 'height': {'magnitude': img_h, 'unit': 'EMU'}},
                    'transform': {'scaleX': 1, 'scaleY': 1, 'translateX': img_x, 'translateY': img_y, 'unit': 'EMU'}
                }
            }
        })

    # Columna Derecha: Card de Información Editorial
    card_r_id = f"card_r_{pid_label}"
    text_r_id = f"text_r_{pid_label}"
    rx, ry, rw, rh = 4150000, 950000, 4620000, 3900000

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

    if is_pending:
        right_segments.extend([
            {
                'text': f"⚠️ PENDIENTE DEL CLIENTE: {pending_notes[pid]}\n\n",
                'style': {'bold': True, 'fontSize': {'magnitude': 8.5, 'unit': 'PT'}, 'foregroundColor': {'opaqueColor': {'rgbColor': COLOR_ORANGE}}, 'fontFamily': 'Montserrat'},
                'fields': 'bold,fontSize,foregroundColor,fontFamily'
            }
        ])

    if p.get('Copy') in ['-', ''] or is_vertical:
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
        obs = p.get('Observaciones', '').strip()
        if obs and obs != '-':
            right_segments.extend([
                {
                    'text': f"📌 Observaciones: {obs}",
                    'style': {'bold': False, 'fontSize': {'magnitude': 8, 'unit': 'PT'}, 'foregroundColor': {'opaqueColor': {'rgbColor': COLOR_TEXT_MUTED}}, 'fontFamily': 'Roboto'},
                    'fields': 'bold,fontSize,foregroundColor,fontFamily'
                }
            ])
    else:
        if p.get('Gancho (Hook)') and p.get('Gancho (Hook)') != '-':
            right_segments.extend([
                {
                    'text': "🎯 GANCHO (HOOK):\n",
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
                'text': "📝 COPYWRITING:\n",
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
    time.sleep(0.4)

print("\n" + "="*60)
print("✅ PRESENTACIÓN PRELIMINAR DE DICIEMBRE 2026 GENERADA CON ÉXITO")
print(f"🔗 URL: https://docs.google.com/presentation/d/{pres_id}/edit")
print("="*60)
