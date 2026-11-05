import os, json, sys, time
from google.oauth2.credentials import Credentials
from googleapiclient.discovery import build

from auth_google import get_drive_service, get_slides_service

TARGET_FOLDER_ID = '1zmFfxQWxzx2HhoW8otCoq8UKZl1ciQKW'
EXISTING_PRES_ID = '17YLNh4oFEy-HY3J8ijlc_aRXhBrYU8ZQtzelnv9YdIQ'

slides_service = get_slides_service()
drive_service = get_drive_service()

def ensure_public(file_id):
    try:
        drive_service.permissions().create(fileId=file_id, body={'role': 'reader', 'type': 'anyone'}).execute()
    except Exception:
        pass
    return f'https://lh3.googleusercontent.com/d/{file_id}'

# Mapeo de assets visuales oficiales desde Drive (últimas versiones disponibles)
assets = {
    "01": ["1naPMtIrXOoZzB-pciX-QApYQtfYcwm_U"], # v002 (Motores MAN)
    "02": [
        "1L7u3zFpTCcW9rXZKGAR0hAn9CsRwOiCc",
        "1gVMg6KSSm-ecSE_u3e1D39MukIhcSwfD",
        "1TC4-518u6j6Qoilj5ApherCHnxJUQ0pz"
    ], # v002 (Cuándo semiarmado - 3 placas)
    "03": ["1FkAZEjJJ_SE_BN6Jb0n-FWpZ3hlVuVHa"], # v002 (Story Cotización Express 9:16)
    "04": [
        "1mShk4ATgMeovxQsmu3DplXTNb7gHuHy7",
        "1NhvcgpM_gDF0TI7DG-Y83iqrTBUfyzmS",
        "1j4sXQedQM0cXIggpwmjB6xEyUT5wLur0"
    ], # v002 (Checklist Primavera - 3 placas)
    "05": ["1fzfzZ-0qbYznZjMUqSHiQJyzmyPWB0u8"], # v001 (Story Encuesta Flota 9:16)
    "06": [
        "1EUvfRtWO2uq_YKLAhiMymVq5mob9n0yP",
        "16ReD06C_mpJ2i-vvtvgsOv79ei2SXG3J"
    ], # v002 (5 Señales Desgaste Embrague - 2 placas)
    "07": [], # Video Reel Teaser (Esperando material)
    "08b": ["1WI5hxuFMTyxavRnDea8vTm7k2SlG3N_n"], # v001 (Placa Estática Envío Express)
    "08": [], # Video Reel Lanzamiento (Esperando material)
    "09": ["1DLGrWliy8hmQ9SdDirTNSmVoHFioQfa3"]  # v001 (Placa Técnica Soluciones Eléctricas)
}

print("Ensuring public access to PNG assets...")
image_urls = {}
for k, ids in assets.items():
    image_urls[k] = [ensure_public(i) for i in ids]

print("Assets prepared successfully.")

# Check or Create Presentation
pres_id = EXISTING_PRES_ID
try:
    pres = slides_service.presentations().get(presentationId=pres_id).execute()
    print(f"Using existing Presentation ID: {pres_id}")
    # Clear all slides except first
    del_reqs = []
    for s in pres.get('slides', [])[1:]:
        del_reqs.append({'deleteObject': {'objectId': s.get('objectId')}})
    if del_reqs:
        slides_service.presentations().batchUpdate(presentationId=pres_id, body={'requests': del_reqs}).execute()
        print(f"Cleared {len(del_reqs)} old slides.")
    # Clear elements on first slide
    first_slide_id = pres['slides'][0]['objectId']
    del_elem_reqs = []
    first_slide = slides_service.presentations().get(presentationId=pres_id).execute()['slides'][0]
    for el in first_slide.get('pageElements', []):
        del_elem_reqs.append({'deleteObject': {'objectId': el.get('objectId')}})
    if del_elem_reqs:
        slides_service.presentations().batchUpdate(presentationId=pres_id, body={'requests': del_elem_reqs}).execute()
        print("Cleared elements on slide 1.")
except Exception as e:
    print(f"Creating new presentation (fallback): {e}")
    title = "RAPA - Calendario Septiembre 2026 RRSS"
    pres = slides_service.presentations().create(body={'title': title}).execute()
    pres_id = pres.get('presentationId')
    first_slide_id = pres['slides'][0]['objectId']
    try:
        file = drive_service.files().get(fileId=pres_id, fields='parents').execute()
        prev_parents = ",".join(file.get('parents', []))
        drive_service.files().update(
            fileId=pres_id,
            addParents=TARGET_FOLDER_ID,
            removeParents=prev_parents,
            fields='id, parents'
        ).execute()
    except Exception:
        pass

# Color constants
COLOR_NAVY = {'red': 0.04, 'green': 0.10, 'blue': 0.20}      # #0A1931
COLOR_BLUE = {'red': 0.00, 'green': 0.35, 'blue': 0.65}      # #005A9C
COLOR_LIGHT_BG = {'red': 0.96, 'green': 0.97, 'blue': 0.98}  # #F4F7FA
COLOR_CARD_BG = {'red': 0.98, 'green': 0.99, 'blue': 1.00}   # #FAFCFF
COLOR_BORDER = {'red': 0.85, 'green': 0.88, 'blue': 0.92}    # #D9E1EB
COLOR_TEXT_MAIN = {'red': 0.10, 'green': 0.15, 'blue': 0.25} # #1A2640
COLOR_TEXT_MUTED = {'red': 0.35, 'green': 0.40, 'blue': 0.48}# #5A667A
COLOR_ORANGE = {'red': 0.95, 'green': 0.40, 'blue': 0.10}    # #F26522
COLOR_WHITE = {'red': 1.0, 'green': 1.0, 'blue': 1.0}
COLOR_YELLOW_BG = {'red': 0.99, 'green': 0.94, 'blue': 0.79} # #FEF0CB
COLOR_RED_BG = {'red': 0.99, 'green': 0.84, 'blue': 0.84}    # #FCD7D7
COLOR_DARK_BOX = {'red': 0.08, 'green': 0.12, 'blue': 0.18}  # #141F2E

def utf16_len(s):
    """Calculate exact length in UTF-16 code units (as required by Google Slides API)."""
    return len(s.encode('utf-16-le')) // 2

def build_styled_text_requests(object_id, segments):
    """
    Builds Google Slides insertText and updateTextStyle requests with exact UTF-16 text range indices.
    Each segment is a dict: {'text': str, 'style': dict, 'fields': str (optional)}
    """
    full_text = "".join([s['text'] for s in segments])
    reqs = [
        {
            'insertText': {
                'objectId': object_id,
                'text': full_text
            }
        }
    ]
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
        'text': "CALENDARIO EDITORIAL - SEPTIEMBRE 2026\n",
        'style': {'bold': True, 'fontSize': {'magnitude': 24, 'unit': 'PT'}, 'foregroundColor': {'opaqueColor': {'rgbColor': COLOR_WHITE}}, 'fontFamily': 'Montserrat'},
        'fields': 'bold,fontSize,foregroundColor,fontFamily'
    },
    {
        'text': "Propuesta Integral de Contenidos para Redes Sociales\n\n",
        'style': {'bold': False, 'fontSize': {'magnitude': 14, 'unit': 'PT'}, 'foregroundColor': {'opaqueColor': {'rgbColor': {'red': 0.8, 'green': 0.88, 'blue': 1.0}}}, 'fontFamily': 'Roboto'},
        'fields': 'bold,fontSize,foregroundColor,fontFamily'
    },
    {
        'text': "• 8 Contenidos Principales de Feed (Carruseles Técnicos, Placas Estáticas y Video Reels)\n• 2 Stories Estratégicas de Interacción y Cotización Directa por WhatsApp\n• Canales: Instagram | Facebook | LinkedIn",
        'style': {'bold': False, 'fontSize': {'magnitude': 11, 'unit': 'PT'}, 'foregroundColor': {'opaqueColor': {'rgbColor': {'red': 0.7, 'green': 0.78, 'blue': 0.9}}}, 'fontFamily': 'Roboto'},
        'fields': 'bold,fontSize,foregroundColor,fontFamily'
    }
]
requests.extend(build_styled_text_requests('cover_text_box', cover_segments))

def add_header(slide_id, title_text, category_text="RAPA | Septiembre 2026"):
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
                    'size': {'width': {'magnitude': 8400000, 'unit': 'EMU'}, 'height': {'magnitude': 650000, 'unit': 'EMU'}},
                    'transform': {'scaleX': 1, 'scaleY': 1, 'translateX': 372000, 'translateY': 180000, 'unit': 'EMU'}
                }
            }
        }
    ]
    h_reqs.extend(build_styled_text_requests(header_id, header_segments))
    h_reqs.extend([
        {
            'createShape': {
                'objectId': line_id,
                'shapeType': 'RECTANGLE',
                'elementProperties': {
                    'pageObjectId': slide_id,
                    'size': {'width': {'magnitude': 8400000, 'unit': 'EMU'}, 'height': {'magnitude': 20000, 'unit': 'EMU'}},
                    'transform': {'scaleX': 1, 'scaleY': 1, 'translateX': 372000, 'translateY': 840000, 'unit': 'EMU'}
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
# SLIDE 2: VISTA GENERAL DE LA ESTRATEGIA (10 PIEZAS)
# ==============================================================================
slide_2_id = "slide_overview"
requests.append({'createSlide': {'objectId': slide_2_id, 'insertionIndex': 1}})
requests.extend(add_header(slide_2_id, "VISTA GENERAL DE CONTENIDOS: SEPTIEMBRE 2026", "Grilla Completa de Publicaciones (10 Piezas)"))

overview_items_r1 = [
    ("01", "09/09", "Motores MAN", "Carrusel Técnico", image_urls["01"][0] if image_urls["01"] else None, "IMAGE"),
    ("02", "11/09", "Cuándo Semiarmado", "Carrusel Técnico", image_urls["02"][0] if image_urls["02"] else None, "IMAGE"),
    ("03", "16/09", "Cotización Rápida", "Story (9:16)", image_urls["03"][0] if image_urls["03"] else None, "STORY"),
    ("04", "18/09", "Checklist Primavera", "Carrusel Técnico", image_urls["04"][0] if image_urls["04"] else None, "IMAGE"),
    ("05", "21/09", "Encuesta Flota", "Story (9:16)", image_urls["05"][0] if image_urls["05"] else None, "STORY"),
]

overview_items_r2 = [
    ("06", "22/09", "Desgaste Embrague", "Carrusel Técnico", image_urls["06"][0] if image_urls["06"] else None, "IMAGE"),
    ("07", "24/09", "Teaser Novedad", "Video Reel", None, "REEL_PENDING"),
    ("08b", "25/09", "Envío Express", "Placa Estática", image_urls["08b"][0] if image_urls["08b"] else None, "IMAGE"),
    ("08", "28/09", "Lanzamiento Línea", "Video Reel", None, "REEL_PENDING"),
    ("09", "30/09", "Soluciones Eléctricas", "Placa Técnica", image_urls["09"][0] if image_urls["09"] else None, "IMAGE"),
]

# Geometry for 5 cards per row
w_c = 1580000
h_c = 1900000
start_x = 372000
spacing_x = 1700000

# Row 1
y_r1 = 980000
for idx, (p_id, p_date, p_name, p_type, p_img, p_kind) in enumerate(overview_items_r1):
    cx = start_x + idx * spacing_x
    card_bg_id = f"ov_card_r1_{idx}"
    txt_id = f"ov_txt_r1_{idx}"
    
    requests.extend([
        {
            'createShape': {
                'objectId': card_bg_id,
                'shapeType': 'RECTANGLE',
                'elementProperties': {
                    'pageObjectId': slide_2_id,
                    'size': {'width': {'magnitude': w_c, 'unit': 'EMU'}, 'height': {'magnitude': h_c, 'unit': 'EMU'}},
                    'transform': {'scaleX': 1, 'scaleY': 1, 'translateX': cx, 'translateY': y_r1, 'unit': 'EMU'}
                }
            }
        },
        {
            'updateShapeProperties': {
                'objectId': card_bg_id,
                'shapeProperties': {
                    'shapeBackgroundFill': {'solidFill': {'color': {'rgbColor': COLOR_WHITE}}},
                    'outline': {'outlineFill': {'solidFill': {'color': {'rgbColor': COLOR_BORDER}}}, 'weight': {'magnitude': 1, 'unit': 'PT'}}
                },
                'fields': 'shapeBackgroundFill,outline'
            }
        }
    ])
    
    if p_kind == "IMAGE" or p_kind == "STORY":
        img_elem_id = f"ov_img_r1_{idx}"
        img_w = 950000 if p_kind == "STORY" else 1420000
        img_h = 1100000
        img_x = cx + (w_c - img_w) // 2
        requests.append({
            'createImage': {
                'objectId': img_elem_id,
                'url': p_img,
                'elementProperties': {
                    'pageObjectId': slide_2_id,
                    'size': {'width': {'magnitude': img_w, 'unit': 'EMU'}, 'height': {'magnitude': img_h, 'unit': 'EMU'}},
                    'transform': {'scaleX': 1, 'scaleY': 1, 'translateX': img_x, 'translateY': y_r1 + 60000, 'unit': 'EMU'}
                }
            }
        })
    else: # REEL_PENDING
        ph_box_id = f"ov_ph_r1_{idx}"
        ph_txt_id = f"ov_phtxt_r1_{idx}"
        requests.extend([
            {
                'createShape': {
                    'objectId': ph_box_id,
                    'shapeType': 'RECTANGLE',
                    'elementProperties': {
                        'pageObjectId': slide_2_id,
                        'size': {'width': {'magnitude': 1420000, 'unit': 'EMU'}, 'height': {'magnitude': 1100000, 'unit': 'EMU'}},
                        'transform': {'scaleX': 1, 'scaleY': 1, 'translateX': cx + 80000, 'translateY': y_r1 + 60000, 'unit': 'EMU'}
                    }
                }
            },
            {
                'updateShapeProperties': {
                    'objectId': ph_box_id,
                    'shapeProperties': {
                        'shapeBackgroundFill': {'solidFill': {'color': {'rgbColor': COLOR_DARK_BOX}}},
                        'outline': {'outlineFill': {'solidFill': {'color': {'rgbColor': COLOR_ORANGE}}}, 'weight': {'magnitude': 1, 'unit': 'PT'}}
                    },
                    'fields': 'shapeBackgroundFill,outline'
                }
            },
            {
                'createShape': {
                    'objectId': ph_txt_id,
                    'shapeType': 'TEXT_BOX',
                    'elementProperties': {
                        'pageObjectId': slide_2_id,
                        'size': {'width': {'magnitude': 1360000, 'unit': 'EMU'}, 'height': {'magnitude': 980000, 'unit': 'EMU'}},
                        'transform': {'scaleX': 1, 'scaleY': 1, 'translateX': cx + 110000, 'translateY': y_r1 + 100000, 'unit': 'EMU'}
                    }
                }
            }
        ])
        ph_segments = [
            {
                'text': "🎬 VIDEO REEL\n\n⏳ Esperando\nmaterial",
                'style': {'bold': True, 'fontSize': {'magnitude': 8, 'unit': 'PT'}, 'foregroundColor': {'opaqueColor': {'rgbColor': COLOR_WHITE}}, 'fontFamily': 'Montserrat'},
                'fields': 'bold,fontSize,foregroundColor,fontFamily'
            }
        ]
        requests.extend(build_styled_text_requests(ph_txt_id, ph_segments))
    
    requests.extend([
        {
            'createShape': {
                'objectId': txt_id,
                'shapeType': 'TEXT_BOX',
                'elementProperties': {
                    'pageObjectId': slide_2_id,
                    'size': {'width': {'magnitude': w_c - 80000, 'unit': 'EMU'}, 'height': {'magnitude': 650000, 'unit': 'EMU'}},
                    'transform': {'scaleX': 1, 'scaleY': 1, 'translateX': cx + 40000, 'translateY': y_r1 + 1180000, 'unit': 'EMU'}
                }
            }
        }
    ])
    card_text_segments = [
        {
            'text': f"PIEZA {p_id} • {p_date}\n",
            'style': {'bold': True, 'fontSize': {'magnitude': 7.5, 'unit': 'PT'}, 'foregroundColor': {'opaqueColor': {'rgbColor': COLOR_ORANGE}}, 'fontFamily': 'Montserrat'},
            'fields': 'bold,fontSize,foregroundColor,fontFamily'
        },
        {
            'text': f"{p_name}\n",
            'style': {'bold': True, 'fontSize': {'magnitude': 8, 'unit': 'PT'}, 'foregroundColor': {'opaqueColor': {'rgbColor': COLOR_NAVY}}, 'fontFamily': 'Montserrat'},
            'fields': 'bold,fontSize,foregroundColor,fontFamily'
        },
        {
            'text': f"{p_type}",
            'style': {'bold': False, 'fontSize': {'magnitude': 7, 'unit': 'PT'}, 'foregroundColor': {'opaqueColor': {'rgbColor': COLOR_TEXT_MUTED}}, 'fontFamily': 'Roboto'},
            'fields': 'bold,fontSize,foregroundColor,fontFamily'
        }
    ]
    requests.extend(build_styled_text_requests(txt_id, card_text_segments))

# Row 2
y_r2 = 3000000
for idx, (p_id, p_date, p_name, p_type, p_img, p_kind) in enumerate(overview_items_r2):
    cx = start_x + idx * spacing_x
    card_bg_id = f"ov_card_r2_{idx}"
    txt_id = f"ov_txt_r2_{idx}"
    
    requests.extend([
        {
            'createShape': {
                'objectId': card_bg_id,
                'shapeType': 'RECTANGLE',
                'elementProperties': {
                    'pageObjectId': slide_2_id,
                    'size': {'width': {'magnitude': w_c, 'unit': 'EMU'}, 'height': {'magnitude': h_c, 'unit': 'EMU'}},
                    'transform': {'scaleX': 1, 'scaleY': 1, 'translateX': cx, 'translateY': y_r2, 'unit': 'EMU'}
                }
            }
        },
        {
            'updateShapeProperties': {
                'objectId': card_bg_id,
                'shapeProperties': {
                    'shapeBackgroundFill': {'solidFill': {'color': {'rgbColor': COLOR_WHITE}}},
                    'outline': {'outlineFill': {'solidFill': {'color': {'rgbColor': COLOR_BORDER}}}, 'weight': {'magnitude': 1, 'unit': 'PT'}}
                },
                'fields': 'shapeBackgroundFill,outline'
            }
        }
    ])
    
    if p_kind == "IMAGE" or p_kind == "STORY":
        img_elem_id = f"ov_img_r2_{idx}"
        img_w = 950000 if p_kind == "STORY" else 1420000
        img_h = 1100000
        img_x = cx + (w_c - img_w) // 2
        requests.append({
            'createImage': {
                'objectId': img_elem_id,
                'url': p_img,
                'elementProperties': {
                    'pageObjectId': slide_2_id,
                    'size': {'width': {'magnitude': img_w, 'unit': 'EMU'}, 'height': {'magnitude': img_h, 'unit': 'EMU'}},
                    'transform': {'scaleX': 1, 'scaleY': 1, 'translateX': img_x, 'translateY': y_r2 + 60000, 'unit': 'EMU'}
                }
            }
        })
    else: # REEL_PENDING
        ph_box_id = f"ov_ph_r2_{idx}"
        ph_txt_id = f"ov_phtxt_r2_{idx}"
        requests.extend([
            {
                'createShape': {
                    'objectId': ph_box_id,
                    'shapeType': 'RECTANGLE',
                    'elementProperties': {
                        'pageObjectId': slide_2_id,
                        'size': {'width': {'magnitude': 1420000, 'unit': 'EMU'}, 'height': {'magnitude': 1100000, 'unit': 'EMU'}},
                        'transform': {'scaleX': 1, 'scaleY': 1, 'translateX': cx + 80000, 'translateY': y_r2 + 60000, 'unit': 'EMU'}
                    }
                }
            },
            {
                'updateShapeProperties': {
                    'objectId': ph_box_id,
                    'shapeProperties': {
                        'shapeBackgroundFill': {'solidFill': {'color': {'rgbColor': COLOR_DARK_BOX}}},
                        'outline': {'outlineFill': {'solidFill': {'color': {'rgbColor': COLOR_ORANGE}}}, 'weight': {'magnitude': 1, 'unit': 'PT'}}
                    },
                    'fields': 'shapeBackgroundFill,outline'
                }
            },
            {
                'createShape': {
                    'objectId': ph_txt_id,
                    'shapeType': 'TEXT_BOX',
                    'elementProperties': {
                        'pageObjectId': slide_2_id,
                        'size': {'width': {'magnitude': 1360000, 'unit': 'EMU'}, 'height': {'magnitude': 980000, 'unit': 'EMU'}},
                        'transform': {'scaleX': 1, 'scaleY': 1, 'translateX': cx + 110000, 'translateY': y_r2 + 100000, 'unit': 'EMU'}
                    }
                }
            }
        ])
        ph_segments = [
            {
                'text': "🎬 VIDEO REEL\n\n⏳ Esperando\nmaterial",
                'style': {'bold': True, 'fontSize': {'magnitude': 8, 'unit': 'PT'}, 'foregroundColor': {'opaqueColor': {'rgbColor': COLOR_WHITE}}, 'fontFamily': 'Montserrat'},
                'fields': 'bold,fontSize,foregroundColor,fontFamily'
            }
        ]
        requests.extend(build_styled_text_requests(ph_txt_id, ph_segments))
        
    requests.extend([
        {
            'createShape': {
                'objectId': txt_id,
                'shapeType': 'TEXT_BOX',
                'elementProperties': {
                    'pageObjectId': slide_2_id,
                    'size': {'width': {'magnitude': w_c - 80000, 'unit': 'EMU'}, 'height': {'magnitude': 650000, 'unit': 'EMU'}},
                    'transform': {'scaleX': 1, 'scaleY': 1, 'translateX': cx + 40000, 'translateY': y_r2 + 1180000, 'unit': 'EMU'}
                }
            }
        }
    ])
    card_text_segments = [
        {
            'text': f"PIEZA {p_id} • {p_date}\n",
            'style': {'bold': True, 'fontSize': {'magnitude': 7.5, 'unit': 'PT'}, 'foregroundColor': {'opaqueColor': {'rgbColor': COLOR_ORANGE}}, 'fontFamily': 'Montserrat'},
            'fields': 'bold,fontSize,foregroundColor,fontFamily'
        },
        {
            'text': f"{p_name}\n",
            'style': {'bold': True, 'fontSize': {'magnitude': 8, 'unit': 'PT'}, 'foregroundColor': {'opaqueColor': {'rgbColor': COLOR_NAVY}}, 'fontFamily': 'Montserrat'},
            'fields': 'bold,fontSize,foregroundColor,fontFamily'
        },
        {
            'text': f"{p_type}",
            'style': {'bold': False, 'fontSize': {'magnitude': 7, 'unit': 'PT'}, 'foregroundColor': {'opaqueColor': {'rgbColor': COLOR_TEXT_MUTED}}, 'fontFamily': 'Roboto'},
            'fields': 'bold,fontSize,foregroundColor,fontFamily'
        }
    ]
    requests.extend(build_styled_text_requests(txt_id, card_text_segments))

# ==============================================================================
# FUNCTION: CREATE PIECE SLIDE WITH EXACT STYLED SEGMENTS
# ==============================================================================
def create_piece_slide(slide_index, p_id, p_title, p_date, p_format, p_pillar, p_channels, p_hook, p_copy, p_hashtags, p_cta, p_visual_art, img_list, is_story=False, is_reel_pending=False):
    s_id = f"slide_p_{p_id}"
    s_requests = [
        {'createSlide': {'objectId': s_id, 'insertionIndex': slide_index}}
    ]
    s_requests.extend(add_header(s_id, f"PIEZA {p_id} • {p_title}", f"RAPA | {p_date} • {p_format}"))
    
    col_left_x = 372000
    col_left_y = 1050000
    col_left_w = 3450000
    col_left_h = 3880000
    
    if is_reel_pending:
        ph_card_id = f"reel_card_{p_id}"
        ph_txt_id = f"reel_txt_{p_id}"
        ph_badge_id = f"reel_badge_{p_id}"
        ph_badgetxt_id = f"reel_badgetxt_{p_id}"
        
        s_requests.extend([
            {
                'createShape': {
                    'objectId': ph_card_id,
                    'shapeType': 'RECTANGLE',
                    'elementProperties': {
                        'pageObjectId': s_id,
                        'size': {'width': {'magnitude': col_left_w, 'unit': 'EMU'}, 'height': {'magnitude': col_left_h, 'unit': 'EMU'}},
                        'transform': {'scaleX': 1, 'scaleY': 1, 'translateX': col_left_x, 'translateY': col_left_y, 'unit': 'EMU'}
                    }
                }
            },
            {
                'updateShapeProperties': {
                    'objectId': ph_card_id,
                    'shapeProperties': {
                        'shapeBackgroundFill': {'solidFill': {'color': {'rgbColor': COLOR_DARK_BOX}}},
                        'outline': {'outlineFill': {'solidFill': {'color': {'rgbColor': COLOR_BORDER}}}, 'weight': {'magnitude': 1, 'unit': 'PT'}}
                    },
                    'fields': 'shapeBackgroundFill,outline'
                }
            },
            {
                'createShape': {
                    'objectId': ph_txt_id,
                    'shapeType': 'TEXT_BOX',
                    'elementProperties': {
                        'pageObjectId': s_id,
                        'size': {'width': {'magnitude': col_left_w - 400000, 'unit': 'EMU'}, 'height': {'magnitude': 2200000, 'unit': 'EMU'}},
                        'transform': {'scaleX': 1, 'scaleY': 1, 'translateX': col_left_x + 200000, 'translateY': col_left_y + 400000, 'unit': 'EMU'}
                    }
                }
            }
        ])
        reel_ph_segments = [
            {
                'text': "🎬\n\n",
                'style': {'fontSize': {'magnitude': 36, 'unit': 'PT'}, 'fontFamily': 'Montserrat'},
                'fields': 'fontSize,fontFamily'
            },
            {
                'text': "FORMATO VIDEO REEL\n(Vertical 9:16)\n\n",
                'style': {'bold': True, 'fontSize': {'magnitude': 14, 'unit': 'PT'}, 'foregroundColor': {'opaqueColor': {'rgbColor': COLOR_WHITE}}, 'fontFamily': 'Montserrat'},
                'fields': 'bold,fontSize,foregroundColor,fontFamily'
            },
            {
                'text': "Pieza audiovisual en proceso de producción y rodaje.",
                'style': {'bold': False, 'fontSize': {'magnitude': 10, 'unit': 'PT'}, 'foregroundColor': {'opaqueColor': {'rgbColor': {'red': 0.75, 'green': 0.82, 'blue': 0.90}}}, 'fontFamily': 'Roboto'},
                'fields': 'bold,fontSize,foregroundColor,fontFamily'
            }
        ]
        s_requests.extend(build_styled_text_requests(ph_txt_id, reel_ph_segments))
        
        # Badge "Esperando material"
        s_requests.extend([
            {
                'createShape': {
                    'objectId': ph_badge_id,
                    'shapeType': 'RECTANGLE',
                    'elementProperties': {
                        'pageObjectId': s_id,
                        'size': {'width': {'magnitude': col_left_w - 600000, 'unit': 'EMU'}, 'height': {'magnitude': 550000, 'unit': 'EMU'}},
                        'transform': {'scaleX': 1, 'scaleY': 1, 'translateX': col_left_x + 300000, 'translateY': col_left_y + 2800000, 'unit': 'EMU'}
                    }
                }
            },
            {
                'updateShapeProperties': {
                    'objectId': ph_badge_id,
                    'shapeProperties': {
                        'shapeBackgroundFill': {'solidFill': {'color': {'rgbColor': COLOR_RED_BG}}},
                        'outline': {'outlineFill': {'solidFill': {'color': {'rgbColor': COLOR_ORANGE}}}, 'weight': {'magnitude': 1.5, 'unit': 'PT'}}
                    },
                    'fields': 'shapeBackgroundFill,outline'
                }
            },
            {
                'createShape': {
                    'objectId': ph_badgetxt_id,
                    'shapeType': 'TEXT_BOX',
                    'elementProperties': {
                        'pageObjectId': s_id,
                        'size': {'width': {'magnitude': col_left_w - 700000, 'unit': 'EMU'}, 'height': {'magnitude': 450000, 'unit': 'EMU'}},
                        'transform': {'scaleX': 1, 'scaleY': 1, 'translateX': col_left_x + 350000, 'translateY': col_left_y + 2850000, 'unit': 'EMU'}
                    }
                }
            }
        ])
        badge_segments = [
            {
                'text': "⏳ ESTADO: ESPERANDO MATERIAL",
                'style': {'bold': True, 'fontSize': {'magnitude': 9.5, 'unit': 'PT'}, 'foregroundColor': {'opaqueColor': {'rgbColor': COLOR_ORANGE}}, 'fontFamily': 'Montserrat'},
                'fields': 'bold,fontSize,foregroundColor,fontFamily'
            }
        ]
        s_requests.extend(build_styled_text_requests(ph_badgetxt_id, badge_segments))

    elif is_story:
        story_w = 2000000
        story_h = 3555555
        story_x = col_left_x + (col_left_w - story_w) // 2
        story_y = col_left_y + (col_left_h - story_h) // 2
        img_id = f"img_p_{p_id}_0"
        s_requests.append({
            'createImage': {
                'objectId': img_id,
                'url': img_list[0],
                'elementProperties': {
                    'pageObjectId': s_id,
                    'size': {'width': {'magnitude': story_w, 'unit': 'EMU'}, 'height': {'magnitude': story_h, 'unit': 'EMU'}},
                    'transform': {'scaleX': 1, 'scaleY': 1, 'translateX': story_x, 'translateY': story_y, 'unit': 'EMU'}
                }
            }
        })
    elif len(img_list) == 1:
        img_id = f"img_p_{p_id}_0"
        s_requests.append({
            'createImage': {
                'objectId': img_id,
                'url': img_list[0],
                'elementProperties': {
                    'pageObjectId': s_id,
                    'size': {'width': {'magnitude': 3450000, 'unit': 'EMU'}, 'height': {'magnitude': 3450000, 'unit': 'EMU'}},
                    'transform': {'scaleX': 1, 'scaleY': 1, 'translateX': col_left_x, 'translateY': col_left_y + (col_left_h - 3450000) // 2, 'unit': 'EMU'}
                }
            }
        })
    elif len(img_list) == 2:
        w_img = 1680000
        h_img = 1680000
        for i, u in enumerate(img_list):
            img_id = f"img_p_{p_id}_{i}"
            s_requests.append({
                'createImage': {
                    'objectId': img_id,
                    'url': u,
                    'elementProperties': {
                        'pageObjectId': s_id,
                        'size': {'width': {'magnitude': w_img, 'unit': 'EMU'}, 'height': {'magnitude': h_img, 'unit': 'EMU'}},
                        'transform': {'scaleX': 1, 'scaleY': 1, 'translateX': col_left_x + i * (w_img + 90000), 'translateY': col_left_y + (col_left_h - h_img) // 2, 'unit': 'EMU'}
                    }
                }
            })
    elif len(img_list) == 3:
        w_top = 1750000
        h_top = 1750000
        w_bot = 1680000
        h_bot = 1680000
        # Image 0 on top centered
        s_requests.append({
            'createImage': {
                'objectId': f"img_p_{p_id}_0",
                'url': img_list[0],
                'elementProperties': {
                    'pageObjectId': s_id,
                    'size': {'width': {'magnitude': w_top, 'unit': 'EMU'}, 'height': {'magnitude': h_top, 'unit': 'EMU'}},
                    'transform': {'scaleX': 1, 'scaleY': 1, 'translateX': col_left_x + (col_left_w - w_top) // 2, 'translateY': col_left_y + 80000, 'unit': 'EMU'}
                }
            }
        })
        # Images 1 and 2 side by side at bottom
        for i, u in enumerate(img_list[1:3]):
            s_requests.append({
                'createImage': {
                    'objectId': f"img_p_{p_id}_{i+1}",
                    'url': u,
                    'elementProperties': {
                        'pageObjectId': s_id,
                        'size': {'width': {'magnitude': w_bot, 'unit': 'EMU'}, 'height': {'magnitude': h_bot, 'unit': 'EMU'}},
                        'transform': {'scaleX': 1, 'scaleY': 1, 'translateX': col_left_x + i * (w_bot + 90000), 'translateY': col_left_y + 1950000, 'unit': 'EMU'}
                    }
                }
            })
    elif len(img_list) >= 4:
        w_img = 1680000
        h_img = 1680000
        positions = [
            (col_left_x, col_left_y + 150000),
            (col_left_x + w_img + 90000, col_left_y + 150000),
            (col_left_x, col_left_y + 150000 + h_img + 90000),
            (col_left_x + w_img + 90000, col_left_y + 150000 + h_img + 90000)
        ]
        for i, u in enumerate(img_list[:4]):
            img_id = f"img_p_{p_id}_{i}"
            px, py = positions[i]
            s_requests.append({
                'createImage': {
                    'objectId': img_id,
                    'url': u,
                    'elementProperties': {
                        'pageObjectId': s_id,
                        'size': {'width': {'magnitude': w_img, 'unit': 'EMU'}, 'height': {'magnitude': h_img, 'unit': 'EMU'}},
                        'transform': {'scaleX': 1, 'scaleY': 1, 'translateX': px, 'translateY': py, 'unit': 'EMU'}
                    }
                }
            })

    # Right side: Content Details Card
    card_x = 4020000
    card_w = 4750000
    card_h = 3880000
    card_y = 1050000
    
    details_bg_id = f"details_bg_{p_id}"
    details_txt_id = f"details_txt_{p_id}"
    
    s_requests.extend([
        {
            'createShape': {
                'objectId': details_bg_id,
                'shapeType': 'RECTANGLE',
                'elementProperties': {
                    'pageObjectId': s_id,
                    'size': {'width': {'magnitude': card_w, 'unit': 'EMU'}, 'height': {'magnitude': card_h, 'unit': 'EMU'}},
                    'transform': {'scaleX': 1, 'scaleY': 1, 'translateX': card_x, 'translateY': card_y, 'unit': 'EMU'}
                }
            }
        },
        {
            'updateShapeProperties': {
                'objectId': details_bg_id,
                'shapeProperties': {
                    'shapeBackgroundFill': {'solidFill': {'color': {'rgbColor': COLOR_WHITE}}},
                    'outline': {'outlineFill': {'solidFill': {'color': {'rgbColor': COLOR_BORDER}}}, 'weight': {'magnitude': 1, 'unit': 'PT'}}
                },
                'fields': 'shapeBackgroundFill,outline'
            }
        },
        {
            'createShape': {
                'objectId': details_txt_id,
                'shapeType': 'TEXT_BOX',
                'elementProperties': {
                    'pageObjectId': s_id,
                    'size': {'width': {'magnitude': card_w - 200000, 'unit': 'EMU'}, 'height': {'magnitude': card_h - 140000, 'unit': 'EMU'}},
                    'transform': {'scaleX': 1, 'scaleY': 1, 'translateX': card_x + 100000, 'translateY': card_y + 70000, 'unit': 'EMU'}
                }
            }
        }
    ])
    
    card_segments = [
        # Metadata Header
        {
            'text': f"📅 Fecha: {p_date}  |  🏷️ Pilar: {p_pillar}\n📱 Redes: {p_channels}  |  📐 Formato: {p_format}\n\n",
            'style': {'bold': True, 'fontSize': {'magnitude': 8, 'unit': 'PT'}, 'foregroundColor': {'opaqueColor': {'rgbColor': COLOR_BLUE}}, 'fontFamily': 'Montserrat'},
            'fields': 'bold,fontSize,foregroundColor,fontFamily'
        },
        # Hook Section
        {
            'text': "🎯 GANCHO / HOOK:\n",
            'style': {'bold': True, 'fontSize': {'magnitude': 8.5, 'unit': 'PT'}, 'foregroundColor': {'opaqueColor': {'rgbColor': COLOR_NAVY}}, 'fontFamily': 'Montserrat'},
            'fields': 'bold,fontSize,foregroundColor,fontFamily'
        },
        {
            'text': f"{p_hook}\n\n",
            'style': {'bold': False, 'fontSize': {'magnitude': 8, 'unit': 'PT'}, 'foregroundColor': {'opaqueColor': {'rgbColor': COLOR_TEXT_MAIN}}, 'fontFamily': 'Roboto'},
            'fields': 'bold,fontSize,foregroundColor,fontFamily'
        }
    ]
    
    if is_story:
        card_segments.extend([
            {
                'text': "🎨 ESTRUCTURA VISUAL & STICKERS INTERACTIVOS:\n",
                'style': {'bold': True, 'fontSize': {'magnitude': 8.5, 'unit': 'PT'}, 'foregroundColor': {'opaqueColor': {'rgbColor': COLOR_BLUE}}, 'fontFamily': 'Montserrat'},
                'fields': 'bold,fontSize,foregroundColor,fontFamily'
            },
            {
                'text': f"{p_visual_art}\n\n",
                'style': {'bold': False, 'fontSize': {'magnitude': 8, 'unit': 'PT'}, 'foregroundColor': {'opaqueColor': {'rgbColor': COLOR_TEXT_MAIN}}, 'fontFamily': 'Roboto'},
                'fields': 'bold,fontSize,foregroundColor,fontFamily'
            },
            {
                'text': "📝 COPYWRITING:\n",
                'style': {'bold': True, 'fontSize': {'magnitude': 8.5, 'unit': 'PT'}, 'foregroundColor': {'opaqueColor': {'rgbColor': COLOR_NAVY}}, 'fontFamily': 'Montserrat'},
                'fields': 'bold,fontSize,foregroundColor,fontFamily'
            },
            {
                'text': "No aplica para formato Story (pieza 100% visual e interactiva).\n\n",
                'style': {'bold': False, 'fontSize': {'magnitude': 8, 'unit': 'PT'}, 'foregroundColor': {'opaqueColor': {'rgbColor': COLOR_TEXT_MUTED}}, 'fontFamily': 'Roboto'},
                'fields': 'bold,fontSize,foregroundColor,fontFamily'
            },
            {
                'text': "🏷️ HASHTAGS:\n",
                'style': {'bold': True, 'fontSize': {'magnitude': 8.5, 'unit': 'PT'}, 'foregroundColor': {'opaqueColor': {'rgbColor': COLOR_NAVY}}, 'fontFamily': 'Montserrat'},
                'fields': 'bold,fontSize,foregroundColor,fontFamily'
            },
            {
                'text': f"{p_hashtags}\n\n",
                'style': {'bold': False, 'fontSize': {'magnitude': 8, 'unit': 'PT'}, 'foregroundColor': {'opaqueColor': {'rgbColor': COLOR_TEXT_MUTED}}, 'fontFamily': 'Roboto'},
                'fields': 'bold,fontSize,foregroundColor,fontFamily'
            },
            {
                'text': "👉 CTA (LLAMADO A LA ACCIÓN):\n",
                'style': {'bold': True, 'fontSize': {'magnitude': 8.5, 'unit': 'PT'}, 'foregroundColor': {'opaqueColor': {'rgbColor': COLOR_ORANGE}}, 'fontFamily': 'Montserrat'},
                'fields': 'bold,fontSize,foregroundColor,fontFamily'
            },
            {
                'text': f"{p_cta}",
                'style': {'bold': False, 'fontSize': {'magnitude': 8, 'unit': 'PT'}, 'foregroundColor': {'opaqueColor': {'rgbColor': COLOR_TEXT_MAIN}}, 'fontFamily': 'Roboto'},
                'fields': 'bold,fontSize,foregroundColor,fontFamily'
            }
        ])
    elif is_reel_pending:
        card_segments.extend([
            {
                'text': "🎬 PROPUESTA VISUAL / GUION TÉCNICO:\n",
                'style': {'bold': True, 'fontSize': {'magnitude': 8.5, 'unit': 'PT'}, 'foregroundColor': {'opaqueColor': {'rgbColor': COLOR_BLUE}}, 'fontFamily': 'Montserrat'},
                'fields': 'bold,fontSize,foregroundColor,fontFamily'
            },
            {
                'text': f"{p_visual_art}\n\n",
                'style': {'bold': False, 'fontSize': {'magnitude': 8, 'unit': 'PT'}, 'foregroundColor': {'opaqueColor': {'rgbColor': COLOR_TEXT_MAIN}}, 'fontFamily': 'Roboto'},
                'fields': 'bold,fontSize,foregroundColor,fontFamily'
            },
            {
                'text': "📝 COPYWRITING / VOZ EN OFF:\n",
                'style': {'bold': True, 'fontSize': {'magnitude': 8.5, 'unit': 'PT'}, 'foregroundColor': {'opaqueColor': {'rgbColor': COLOR_NAVY}}, 'fontFamily': 'Montserrat'},
                'fields': 'bold,fontSize,foregroundColor,fontFamily'
            },
            {
                'text': f"{p_copy}\n\n",
                'style': {'bold': False, 'fontSize': {'magnitude': 8, 'unit': 'PT'}, 'foregroundColor': {'opaqueColor': {'rgbColor': COLOR_TEXT_MAIN}}, 'fontFamily': 'Roboto'},
                'fields': 'bold,fontSize,foregroundColor,fontFamily'
            },
            {
                'text': "🏷️ HASHTAGS:\n",
                'style': {'bold': True, 'fontSize': {'magnitude': 8.5, 'unit': 'PT'}, 'foregroundColor': {'opaqueColor': {'rgbColor': COLOR_NAVY}}, 'fontFamily': 'Montserrat'},
                'fields': 'bold,fontSize,foregroundColor,fontFamily'
            },
            {
                'text': f"{p_hashtags}\n\n",
                'style': {'bold': False, 'fontSize': {'magnitude': 8, 'unit': 'PT'}, 'foregroundColor': {'opaqueColor': {'rgbColor': COLOR_TEXT_MUTED}}, 'fontFamily': 'Roboto'},
                'fields': 'bold,fontSize,foregroundColor,fontFamily'
            },
            {
                'text': "👉 CTA (LLAMADO A LA ACCIÓN):\n",
                'style': {'bold': True, 'fontSize': {'magnitude': 8.5, 'unit': 'PT'}, 'foregroundColor': {'opaqueColor': {'rgbColor': COLOR_ORANGE}}, 'fontFamily': 'Montserrat'},
                'fields': 'bold,fontSize,foregroundColor,fontFamily'
            },
            {
                'text': f"{p_cta}",
                'style': {'bold': False, 'fontSize': {'magnitude': 8, 'unit': 'PT'}, 'foregroundColor': {'opaqueColor': {'rgbColor': COLOR_TEXT_MAIN}}, 'fontFamily': 'Roboto'},
                'fields': 'bold,fontSize,foregroundColor,fontFamily'
            }
        ])
    else:
        card_segments.extend([
            {
                'text': "📝 COPYWRITING PERSUASIVO:\n",
                'style': {'bold': True, 'fontSize': {'magnitude': 8.5, 'unit': 'PT'}, 'foregroundColor': {'opaqueColor': {'rgbColor': COLOR_NAVY}}, 'fontFamily': 'Montserrat'},
                'fields': 'bold,fontSize,foregroundColor,fontFamily'
            },
            {
                'text': f"{p_copy}\n\n",
                'style': {'bold': False, 'fontSize': {'magnitude': 8, 'unit': 'PT'}, 'foregroundColor': {'opaqueColor': {'rgbColor': COLOR_TEXT_MAIN}}, 'fontFamily': 'Roboto'},
                'fields': 'bold,fontSize,foregroundColor,fontFamily'
            },
            {
                'text': "🏷️ HASHTAGS:\n",
                'style': {'bold': True, 'fontSize': {'magnitude': 8.5, 'unit': 'PT'}, 'foregroundColor': {'opaqueColor': {'rgbColor': COLOR_NAVY}}, 'fontFamily': 'Montserrat'},
                'fields': 'bold,fontSize,foregroundColor,fontFamily'
            },
            {
                'text': f"{p_hashtags}\n\n",
                'style': {'bold': False, 'fontSize': {'magnitude': 8, 'unit': 'PT'}, 'foregroundColor': {'opaqueColor': {'rgbColor': COLOR_TEXT_MUTED}}, 'fontFamily': 'Roboto'},
                'fields': 'bold,fontSize,foregroundColor,fontFamily'
            },
            {
                'text': "👉 CTA (LLAMADO A LA ACCIÓN):\n",
                'style': {'bold': True, 'fontSize': {'magnitude': 8.5, 'unit': 'PT'}, 'foregroundColor': {'opaqueColor': {'rgbColor': COLOR_ORANGE}}, 'fontFamily': 'Montserrat'},
                'fields': 'bold,fontSize,foregroundColor,fontFamily'
            },
            {
                'text': f"{p_cta}",
                'style': {'bold': False, 'fontSize': {'magnitude': 8, 'unit': 'PT'}, 'foregroundColor': {'opaqueColor': {'rgbColor': COLOR_TEXT_MAIN}}, 'fontFamily': 'Roboto'},
                'fields': 'bold,fontSize,foregroundColor,fontFamily'
            }
        ])
        
    s_requests.extend(build_styled_text_requests(details_txt_id, card_segments))
    return s_requests

# ==============================================================================
# BUILD SLIDES FOR ALL 10 PIECES
# ==============================================================================

# Pieza 01
requests.extend(create_piece_slide(
    slide_index=2,
    p_id="01",
    p_title="Motores MAN Semiarmados en RAPA",
    p_date="09/09/2026",
    p_format="Carrusel Técnico",
    p_pillar="Producto / Venta",
    p_channels="Instagram, Facebook, LinkedIn",
    p_hook="Rendimiento y máxima durabilidad para la línea pesada: Camiones VW con motor MAN semiarmados en RAPA.",
    p_copy="En el transporte de carga pesada, la confiabilidad mecánica del motor es clave para mantener tus unidades operativas y rentables. 🚛 En RAPA disponemos de motores MAN semiarmados para camiones VW, la solución óptima para restaurar la potencia original de tu camión con repuestos de máxima exigencia técnica.\n\n¿Por qué elegirnos?\n✔️ Componentes probados bajo rigurosos controles de calidad.\n🛠️ Solución eficiente para reparaciones integrales de motor.\n⚙️ Asesoramiento técnico especializado y atención personalizada.\n\nConsultá stock disponible e información técnica escribiendo a nuestro equipo de ventas.",
    p_hashtags="#RAPA #RepuestosCamiones #MotoresMAN #LineaPesada #Camioneros #TransporteDeCarga #camionesvw #mand0836 #mand0834",
    p_cta="Escribinos por whatsapp: hace clic en el link de nuestra bio o visitanos en Av. Bartolomé Mitre 1154, Florida Oeste",
    p_visual_art="Carátula: 'CAMIONES VW CON MOTOR MAN SEMIARMADOS' en grande con foto de motor sobre fondo blanco y sello de garantía. Slide 2: Checklist de componentes.",
    img_list=image_urls["01"]
))

# Pieza 02
requests.extend(create_piece_slide(
    slide_index=3,
    p_id="02",
    p_title="¿Cuándo conviene un motor semiarmado?",
    p_date="11/09/2026",
    p_format="Carrusel Técnico (3 Placas)",
    p_pillar="Educativo / Técnico",
    p_channels="Instagram, Facebook, LinkedIn",
    p_hook="¿Cuándo te conviene optar por un motor semiarmado para tu unidad?",
    p_copy="Ante una falla de gran magnitud en el motor de un vehículo comercial, optimizar los tiempos de parada en taller es fundamental para la rentabilidad de tu flota. ⚙️ Un motor semiarmado es una unidad compuesta por el block de cilindros, cigüeñal, pistones, bielas y cojinetes ensamblados de fábrica.\n\nVentajas técnicas:\n1️⃣ Menor costo de mano de obra en taller.\n2️⃣ Ahorro de tiempo de armado del motor.\n\nEn RAPA contamos con asesoramiento especializado para guiarte en la elección exacta según el modelo de tu camión. 🚛",
    p_hashtags="#MecanicaPesada #MotoresSemiarmados #RAPARepuestos #MantenimientoDeFlotas #Ford #Volkswagen",
    p_cta="Hacé clic en el link de nuestra bio y escribinos",
    p_visual_art="Carátula: '¿CUÁNDO CONVIENE UN MOTOR SEMIARMADO?' sobre placa azul institucional. Slides 2-3: Las 2 ventajas clave (1- Menor costo de mano de obra, 2- Ahorro de tiempo de armado).",
    img_list=image_urls["02"]
))

# Pieza 03 (Story Cotización Express)
requests.extend(create_piece_slide(
    slide_index=4,
    p_id="03",
    p_title="Story: Cotización Express en 2 Minutos",
    p_date="16/09/2026",
    p_format="Story (Vertical 9:16)",
    p_pillar="Educativo / Comercial",
    p_channels="Instagram, Facebook",
    p_hook="¿Tenés que cotizar un repuesto para tu camión? Hacelo en 2 minutos.",
    p_copy="",
    p_hashtags="#RAPA #RepuestosCamiones #CotizacionExpress",
    p_cta="Hacé clic en el link de nuestra bio y escribinos",
    p_visual_art="Story vertical (1 sola placa 9:16): Placa azul institucional con titular '¿Querés que te coticemos más rápido?' + checklist visual (Marca / Modelo / Año / Nro de motor / Código o foto de la pieza) + Sticker interactivo de 'Escribinos y te ayudamos' con link a WhatsApp.",
    img_list=image_urls["03"],
    is_story=True
))

# Pieza 04
requests.extend(create_piece_slide(
    slide_index=5,
    p_id="04",
    p_title="Checklist Técnico de Primavera en Ruta",
    p_date="18/09/2026",
    p_format="Carrusel Técnico (3 Placas)",
    p_pillar="Institucional / Estacional",
    p_channels="Instagram, Facebook",
    p_hook="Se viene la primavera y las rutas no dan tregua: anticipá las altas temperaturas y revisá los sistemas clave.",
    p_copy="Con el incremento de las temperaturas estacionales, anticipar las altas exigencias térmicas en ruta es clave para tus unidades. ☀️ Evitá paradas no programadas realizando una inspección preventiva de los componentes críticos.\n\nChecklist de Primavera:\n1️⃣ Sistema de Refrigeración: Radiador, mangueras, bomba de agua y termostato.\n2️⃣ Sistema Eléctrico: Alternador, sensores y batería.\n3️⃣ Mangueras y Correas de distribución/accesorios.\n\nEn RAPA disponemos de stock permanente para que salgas a la ruta con tranquilidad. 🚛",
    p_hashtags="#MantenimientoPreventivo #RefrigeracionCamiones #PrimaveraEnRuta #RAPASACIF",
    p_cta="Escribinos haciendo clic en el link de nuestra bio.",
    p_visual_art="Carátula: 'ANTICIPÁ LAS ALTAS TEMPERATURAS EN RUTA' con ícono de sol y camión. Slides 2-4: Puntos de inspección clave (Refrigeración, Eléctrico, Mangueras y Correas).",
    img_list=image_urls["04"]
))

# Pieza 05 (Story Encuesta Flota)
requests.extend(create_piece_slide(
    slide_index=6,
    p_id="05",
    p_title="Story: Encuesta de Flota por Línea",
    p_date="21/09/2026",
    p_format="Story (Vertical 9:16)",
    p_pillar="Interacción / Diagnóstico",
    p_channels="Instagram, Facebook, LinkedIn",
    p_hook="Encuesta en Flota: ¿Qué repuestos estás buscando?",
    p_copy="",
    p_hashtags="#RAPA #Camiones #Ford #Volkswagen #Cummins #MAN",
    p_cta="Escribinos haciendo clic en el link de nuestra bio.",
    p_visual_art="Story vertical (1 sola placa 9:16): Gráfica técnica con logos de marcas y Sticker interactivo de encuesta con 4 opciones: [Motores Cummins / Motores MAN / Repuestos Ford / Repuestos VW] + texto 'Votá y consultanos stock'.",
    img_list=image_urls["05"],
    is_story=True
))

# Pieza 06
requests.extend(create_piece_slide(
    slide_index=7,
    p_id="06",
    p_title="5 Señales de Desgaste en el Embrague",
    p_date="22/09/2026",
    p_format="Carrusel Técnico (2 Placas)",
    p_pillar="Técnico / Solución",
    p_channels="Instagram, Facebook, LinkedIn",
    p_hook="5 indicadores técnicos de desgaste en el sistema de embrague de tu camión.",
    p_copy="El sistema de embrague se somete a esfuerzos de fricción y torque continuos en el transporte de carga. ⚠️ Detectar las señales de fatiga a tiempo te previene de averías mayores.\n\nPrincipales señales de alerta:\n1️⃣ Patinamiento del embrague.\n2️⃣ Ruido al cambiar de marcha.\n3️⃣ Olor a fricción excesiva.\n4️⃣ Vibración al arrancar.\n5️⃣ Pedal duro.\n\nAnte cualquiera de estos síntomas, consultanos por el kit de embrague adecuado para tu modelo en RAPA. 🛠️",
    p_hashtags="#Embragues #MecanicaCamiones #DiagnosticoTecnico #RAPARepuestos #Transportistas",
    p_cta="Atención especializada de lunes a viernes en Av. Bartolomé Mitre 1154, Florida Oeste",
    p_visual_art="Carátula: '5 SEÑALES DE DESGASTE EN TU EMBRAGUE' con señal de advertencia ⚠️. Slides 2-6: Síntoma técnico por placa.",
    img_list=image_urls["06"]
))

# Pieza 07 (Reel Teaser - Esperando material)
requests.extend(create_piece_slide(
    slide_index=8,
    p_id="07",
    p_title="Teaser: Algo nuevo está por llegar a RAPA",
    p_date="24/09/2026",
    p_format="Video Reel (Teaser 9:16)",
    p_pillar="Novedad / Teaser",
    p_channels="Instagram, Facebook, LinkedIn",
    p_hook="Algo nuevo está por llegar a RAPA.",
    p_copy="En RAPA continuamos evolucionando para brindarte soluciones repuesteras de máxima confiabilidad. 🚛\n\nMuy pronto vamos a presentar oficialmente nuestra nueva línea de embragues de camiones de importación propia. ⚙️\n\nUn producto diseñado bajo estrictos estándares de ingeniería para responder al trabajo pesado en rutas de todo el país. 📍 Estate atento a nuestras próximas novedades.",
    p_hashtags="#EmbraguesCamiones #NovedadRAPA #ImportacionPropia #LineaPesada #Repuestos",
    p_cta="Guardá esta publicación y seguí nuestras redes para conocer el lanzamiento a fin de mes.",
    p_visual_art="Reel 0-3s: Primer plano a caja sellada con texto flotante misterioso 'ALGO NUEVO LLEGA A RAPA'. Transición a logo RAPA. (Pospuesto por falta de material audiovisual).",
    img_list=[],
    is_reel_pending=True
))

# Pieza 08b (Placa Estática Envío Express - NUEVA)
requests.extend(create_piece_slide(
    slide_index=9,
    p_id="08b",
    p_title="Envío Express: Tu Camión en Ruta sin Demoras",
    p_date="25/09/2026",
    p_format="Placa Estática",
    p_pillar="Servicio / Solución Comercial",
    p_channels="Instagram, Facebook",
    p_hook="⚡ ENVÍO EXPRESS: TU CAMIÓN EN RUTA SIN DEMORAS",
    p_copy="En el transporte de carga, cada hora cuenta. 🚛 Por eso contamos con un servicio logístico ágil para que tu unidad no se quede frenada por falta de repuestos:\n\n⏱️ Entregas express en menos de 3 horas en CABA y GBA.\n📦 Despacho en el día hacia todo el país para que tu pedido salga sin demoras.\n⚙️ Stock permanente en líneas pesadas y comerciales Ford, VW, Cummins y MAN.\n\nPedí tu cotización por WhatsApp y coordinamos tu entrega. 🛠️",
    p_hashtags="#repuestosrapa #camiones #lineapesada #envioexpress #caba #gba #ford #volkswagen #cummins #transportedecarga",
    p_cta="Hacé clic en el link de nuestra bio y cotizá por WhatsApp.",
    p_visual_art="Placa institucional única: Imagen técnica de fondo (camión/taller) con bloques de texto claros y legibles: • TITULAR PRINCIPAL: ENVÍO EXPRESS | TUS REPUESTOS SIN PERDER TIEMPO • BENEFICIO 1: Entregas express en menos de 3 horas en CABA y GBA • BENEFICIO 2: Despachamos en el día hacia todo el país • CIERRE EN PLACA: Asesoramiento y cotización rápida por WhatsApp + Logo RAPA.",
    img_list=image_urls["08b"]
))

# Pieza 08 (Reel Lanzamiento - Esperando material)
requests.extend(create_piece_slide(
    slide_index=10,
    p_id="08",
    p_title="Lanzamiento: Nueva Línea de Embragues RAPA",
    p_date="28/09/2026",
    p_format="Video Reel (Lanzamiento 9:16)",
    p_pillar="Producto / Lanzamiento",
    p_channels="Instagram, TikTok, Facebook",
    p_hook="Te presentamos la nueva línea de embragues RAPA de importación directa.",
    p_copy="Te presentamos oficialmente la nueva línea de embragues para camiones de importación directa RAPA. ⚙️\n\nDesarrollados para responder al trabajo intensivo y a las exigencias térmicas del transporte de carga en Argentina, nuestros kits te garantizan un acoplamiento suave, alta resistencia al desgaste y durabilidad prolongada.\n\n📦 Disponibles para entregas inmediatas en nuestro local comercial y envíos a todo el país. 🚛",
    p_hashtags="#LanzamientoRAPA #EmbraguesDeCamion #ImportacionDirecta #RepuestosMecanicos #Camiones",
    p_cta="Hacé clic en el link de nuestra bio y escribinos",
    p_visual_art="Reel 0-3s: Texto en pantalla 'NUEVA LÍNEA DE EMBRAGUES IMPORTACIÓN DIRECTA'. Tomas dinámicas del kit de embrague. (Pospuesto por falta de material audiovisual).",
    img_list=[],
    is_reel_pending=True
))

# Pieza 09
requests.extend(create_piece_slide(
    slide_index=11,
    p_id="09",
    p_title="Soluciones Eléctricas Ford & Volkswagen",
    p_date="30/09/2026",
    p_format="Placa Técnica",
    p_pillar="Producto / Venta",
    p_channels="Instagram, Facebook, LinkedIn",
    p_hook="Sensores y componentes del sistema eléctrico para camiones Ford y Volkswagen.",
    p_copy="La precisión electrónica de los motores modernos requiere sensores y componentes eléctricos de máxima confiabilidad. ⚡ En RAPA contamos con una amplia gama de soluciones eléctricas para tu camión Ford o Volkswagen:\n\n🔌 Sensores de presión y temperatura.\n🔄 Sensores de cigüeñal y árbol de levas.\n⚡ Solenoides, relés e interruptores.\n\nAsegurá la lectura precisa de la computadora de tu camión. 🚛",
    p_hashtags="#SensoresCamiones #ElectricidadPesada #FordCargo #VolkswagenConstellation #RAPA",
    p_cta="Hacé clic en el link de nuestra bio y escribinos",
    p_visual_art="Placa técnica: Esquema con sensores etiquetados sobre camión Cargo/Constellation y texto 'SOLUCIONES ELÉCTRICAS'.",
    img_list=image_urls["09"]
))

# ==============================================================================
# SLIDE 13: ESTRATEGIA DE STORIES E INTERACCIÓN
# ==============================================================================
slide_stories_id = "slide_stories_detail"
requests.append({'createSlide': {'objectId': slide_stories_id, 'insertionIndex': 12}})
requests.extend(add_header(slide_stories_id, "ESTRATEGIA DE HISTORIAS INTERACTIVAS (STORIES)", "Interacción Dinámica & Derivación Comercial"))

s1_id = "story_card_1"
s1_txt_id = "story_txt_1"

requests.extend([
    {
        'createShape': {
            'objectId': s1_id,
            'shapeType': 'RECTANGLE',
            'elementProperties': {
                'pageObjectId': slide_stories_id,
                'size': {'width': {'magnitude': 4100000, 'unit': 'EMU'}, 'height': {'magnitude': 3880000, 'unit': 'EMU'}},
                'transform': {'scaleX': 1, 'scaleY': 1, 'translateX': 372000, 'translateY': 1050000, 'unit': 'EMU'}
            }
        }
    },
    {
        'updateShapeProperties': {
            'objectId': s1_id,
            'shapeProperties': {
                'shapeBackgroundFill': {'solidFill': {'color': {'rgbColor': COLOR_WHITE}}},
                'outline': {'outlineFill': {'solidFill': {'color': {'rgbColor': COLOR_BLUE}}}, 'weight': {'magnitude': 1.5, 'unit': 'PT'}}
            },
            'fields': 'shapeBackgroundFill,outline'
        }
    },
    {
        'createShape': {
            'objectId': s1_txt_id,
            'shapeType': 'TEXT_BOX',
            'elementProperties': {
                'pageObjectId': slide_stories_id,
                'size': {'width': {'magnitude': 3850000, 'unit': 'EMU'}, 'height': {'magnitude': 3650000, 'unit': 'EMU'}},
                'transform': {'scaleX': 1, 'scaleY': 1, 'translateX': 500000, 'translateY': 1150000, 'unit': 'EMU'}
            }
        }
    }
])

s1_segments = [
    {
        'text': "📸 STORY 03: \"¿QUERÉS QUE TE COTICEMOS MÁS RÁPIDO?\"\n",
        'style': {'bold': True, 'fontSize': {'magnitude': 10, 'unit': 'PT'}, 'foregroundColor': {'opaqueColor': {'rgbColor': COLOR_NAVY}}, 'fontFamily': 'Montserrat'},
        'fields': 'bold,fontSize,foregroundColor,fontFamily'
    },
    {
        'text': "• Fecha: 16/09/2026  |  Canales: Instagram, Facebook\n• Formato: Placa vertical única 9:16 con llamado a la acción inmediato.\n\n🎯 Objetivo Estratégico:\nAgilizar el flujo de consultas comerciales educando al cliente para enviar datos exactos.\n\n📋 Estructura Gráfica:\n1. Cabecera institucional con isotipo RAPA.\n2. Titular de impacto: \"¿QUERÉS QUE TE COTICEMOS MÁS RÁPIDO?\".\n3. Checklist de 5 datos: Marca, Modelo, Año, Nro de motor, Código o foto.\n4. Sticker Interactivo: \"Escribinos y te ayudamos\" con link directo a WhatsApp.",
        'style': {'fontSize': {'magnitude': 8.5, 'unit': 'PT'}, 'foregroundColor': {'opaqueColor': {'rgbColor': COLOR_TEXT_MAIN}}, 'fontFamily': 'Roboto'},
        'fields': 'fontSize,foregroundColor,fontFamily'
    }
]
requests.extend(build_styled_text_requests(s1_txt_id, s1_segments))

s2_id = "story_card_2"
s2_txt_id = "story_txt_2"

requests.extend([
    {
        'createShape': {
            'objectId': s2_id,
            'shapeType': 'RECTANGLE',
            'elementProperties': {
                'pageObjectId': slide_stories_id,
                'size': {'width': {'magnitude': 4100000, 'unit': 'EMU'}, 'height': {'magnitude': 3880000, 'unit': 'EMU'}},
                'transform': {'scaleX': 1, 'scaleY': 1, 'translateX': 4672000, 'translateY': 1050000, 'unit': 'EMU'}
            }
        }
    },
    {
        'updateShapeProperties': {
            'objectId': s2_id,
            'shapeProperties': {
                'shapeBackgroundFill': {'solidFill': {'color': {'rgbColor': COLOR_WHITE}}},
                'outline': {'outlineFill': {'solidFill': {'color': {'rgbColor': COLOR_ORANGE}}}, 'weight': {'magnitude': 1.5, 'unit': 'PT'}}
            },
            'fields': 'shapeBackgroundFill,outline'
        }
    },
    {
        'createShape': {
            'objectId': s2_txt_id,
            'shapeType': 'TEXT_BOX',
            'elementProperties': {
                'pageObjectId': slide_stories_id,
                'size': {'width': {'magnitude': 3850000, 'unit': 'EMU'}, 'height': {'magnitude': 3650000, 'unit': 'EMU'}},
                'transform': {'scaleX': 1, 'scaleY': 1, 'translateX': 4800000, 'translateY': 1150000, 'unit': 'EMU'}
            }
        }
    }
])

s2_segments = [
    {
        'text': "📸 STORY 05: \"ENCUESTA DE LÍNEAS EN FLOTA\"\n",
        'style': {'bold': True, 'fontSize': {'magnitude': 10, 'unit': 'PT'}, 'foregroundColor': {'opaqueColor': {'rgbColor': COLOR_ORANGE}}, 'fontFamily': 'Montserrat'},
        'fields': 'bold,fontSize,foregroundColor,fontFamily'
    },
    {
        'text': "• Fecha: 21/09/2026  |  Canales: Instagram, Facebook, LinkedIn\n• Formato: Placa vertical única 9:16 con Sticker de encuesta interactivo.\n\n🎯 Objetivo Estratégico:\nSegmentación comercial y detección de necesidades de stock por marca.\n\n📋 Estructura Gráfica:\n1. Cabecera técnica con logos de líneas pesadas.\n2. Pregunta de encuesta: \"¿Qué repuestos estás buscando?\".\n3. Sticker de 4 opciones: [Motores Cummins] • [Motores MAN] • [Repuestos Ford] • [Repuestos VW].\n4. Texto inferior de llamado: \"Votá y consultanos stock\" con derivación a WhatsApp/Bio.",
        'style': {'fontSize': {'magnitude': 8.5, 'unit': 'PT'}, 'foregroundColor': {'opaqueColor': {'rgbColor': COLOR_TEXT_MAIN}}, 'fontFamily': 'Roboto'},
        'fields': 'fontSize,foregroundColor,fontFamily'
    }
]
requests.extend(build_styled_text_requests(s2_txt_id, s2_segments))

# ==============================================================================
# SLIDE 14: CIERRE Y PRÓXIMOS PASOS
# ==============================================================================
slide_close_id = "slide_closing"
requests.append({'createSlide': {'objectId': slide_close_id, 'insertionIndex': 13}})
requests.extend(add_header(slide_close_id, "PRÓXIMOS PASOS & CRONOGRAMA DE PUBLICACIÓN", "Planificación y Cronograma Estratégico"))

close_card_id = "close_card"
close_txt_id = "close_txt"

requests.extend([
    {
        'createShape': {
            'objectId': close_card_id,
            'shapeType': 'RECTANGLE',
            'elementProperties': {
                'pageObjectId': slide_close_id,
                'size': {'width': {'magnitude': 8400000, 'unit': 'EMU'}, 'height': {'magnitude': 3880000, 'unit': 'EMU'}},
                'transform': {'scaleX': 1, 'scaleY': 1, 'translateX': 372000, 'translateY': 1050000, 'unit': 'EMU'}
            }
        }
    },
    {
        'updateShapeProperties': {
            'objectId': close_card_id,
            'shapeProperties': {
                'shapeBackgroundFill': {'solidFill': {'color': {'rgbColor': COLOR_WHITE}}},
                'outline': {'outlineFill': {'solidFill': {'color': {'rgbColor': COLOR_BORDER}}}, 'weight': {'magnitude': 1, 'unit': 'PT'}}
            },
            'fields': 'shapeBackgroundFill,outline'
        }
    },
    {
        'createShape': {
            'objectId': close_txt_id,
            'shapeType': 'TEXT_BOX',
            'elementProperties': {
                'pageObjectId': slide_close_id,
                'size': {'width': {'magnitude': 8000000, 'unit': 'EMU'}, 'height': {'magnitude': 3500000, 'unit': 'EMU'}},
                'transform': {'scaleX': 1, 'scaleY': 1, 'translateX': 572000, 'translateY': 1200000, 'unit': 'EMU'}
            }
        }
    }
])

close_segments = [
    {
        'text': "🚀 FLUJO DE VALIDACIÓN & CRONOGRAMA DE PUBLICACIÓN:\n\n",
        'style': {'bold': True, 'fontSize': {'magnitude': 11, 'unit': 'PT'}, 'foregroundColor': {'opaqueColor': {'rgbColor': COLOR_NAVY}}, 'fontFamily': 'Montserrat'},
        'fields': 'bold,fontSize,foregroundColor,fontFamily'
    },
    {
        'text': "1️⃣ Validación del Cliente:\n   • Revisión y aprobación final de copys, hashtags y piezas gráficas.\n   • Ajustes o comentarios sobre fechas y orden de publicación.\n\n2️⃣ Producción Audiovisual de Reels (Piezas 07 y 08):\n   • Recepción de material grabado (unboxing de cajas y kit de embrague).\n   • Edición dinámica de 0-30s con texto en pantalla y locución.\n\n3️⃣ Programación & Publicación:\n   • Programación en Meta Business Suite en días y horarios de mayor tráfico del transporte pesado (Martes a Jueves 07:00 a 09:00 hs y 18:00 a 20:00 hs).\n\n4️⃣ Novedades y Campaña de Octubre 2026:\n   • Lanzamiento oficial de la línea de embragues de camiones de importación propia RAPA.\n   • Efeméride sectorial: 05/10 Día del Camino y de la Educación Vial (Foco en mantenimiento de frenos, dirección y seguridad en ruta).\n\n📞 Mesa de Ayuda y Contacto:\nEquipo de Marketing & Cuentas RAPA",
        'style': {'fontSize': {'magnitude': 8.5, 'unit': 'PT'}, 'foregroundColor': {'opaqueColor': {'rgbColor': COLOR_TEXT_MAIN}}, 'fontFamily': 'Roboto'},
        'fields': 'fontSize,foregroundColor,fontFamily'
    }
]
requests.extend(build_styled_text_requests(close_txt_id, close_segments))

print(f"Executing batch update with {len(requests)} requests...")
try:
    response = slides_service.presentations().batchUpdate(
        presentationId=pres_id,
        body={'requests': requests}
    ).execute()
    presentation_url = f"https://docs.google.com/presentation/d/{pres_id}/edit"
    print("\n=======================================================")
    print("PRESENTACION ACTUALIZADA CON EXITO!")
    print(f"URL: {presentation_url}")
    print(f"Carpeta en Drive: {TARGET_FOLDER_ID}")
    print(f"Total Slides generadas: 14")
    print("=======================================================\n")
except Exception as e:
    print(f"Error during batchUpdate: {e}")
    sys.exit(1)
