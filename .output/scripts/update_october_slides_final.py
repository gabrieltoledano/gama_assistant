import sys
import os

sys.stdout.reconfigure(encoding='utf-8')
sys.path.append(os.path.abspath('.'))
sys.path.append(os.path.abspath('.output/Scripts'))

from auth_google import get_slides_service

slides_service = get_slides_service()
pres_id = '1CeIWzJtq8C45TgYIt13P1oekEcs_N5DuNuTrZiINavg'

# IDs de Drive
audience_fb_id = '1zyq8uOlkyu1O_vRW66xjF6APnzjay5cy'
audience_ig_id = '10trBSX1ArlFQenKdau79quNYKgYyM9Jz'

# IDs de piezas de Octubre
# Top 1: Pieza 02 (Atención al cliente - Reel): 1AEtjBtDRZQ7ymZEw_OS36JSVgsDVA9Xd
# Top 2: Pieza 04 (Evitá comprar repuesto equivocado - Carrusel): 1zyu3gv64nXp-A2BF-fW5XzMOU8-P90ap
# Top 3: Pieza 01 (Radiadores de agua - Placa): 1w_T_h7YGVfy7b_QPY1nBPJwTx1SlwBMi
# Top Secundario / Reel 2: Pieza 08 (Embrague): 1vrU7-i6iAL6uFH84QQE1w6nzkH2-Ia9D

img_pieza_02 = '1AEtjBtDRZQ7ymZEw_OS36JSVgsDVA9Xd'
img_pieza_04 = '1zyu3gv64nXp-A2BF-fW5XzMOU8-P90ap'
img_pieza_01 = '1w_T_h7YGVfy7b_QPY1nBPJwTx1SlwBMi'
img_pieza_08 = '1vrU7-i6iAL6uFH84QQE1w6nzkH2-Ia9D'

def get_url(drive_id):
    return f'https://lh3.googleusercontent.com/d/{drive_id}'

requests = [
    # -------------------------------------------------------------
    # SLIDE 2: Resumen Instagram
    # Público: 3.007 (+26 netos ganados en oct)
    # Alcance: 30.900 (vs 153.300 mes anterior)
    # Interacciones: 87 (vs 21 mes anterior)
    # -------------------------------------------------------------
    {'deleteText': {'objectId': 'g3954eb5037f_0_9', 'textRange': {'type': 'ALL'}}},
    {'insertText': {'objectId': 'g3954eb5037f_0_9', 'text': 'Público\n3.007\n42 follows\n16 unfollows\n', 'insertionIndex': 0}},

    {'deleteText': {'objectId': 'g3954eb5037f_0_10', 'textRange': {'type': 'ALL'}}},
    {'insertText': {'objectId': 'g3954eb5037f_0_10', 'text': 'Alcance\n30.900\n(61% de anuncios)\nvs 153.300\n', 'insertionIndex': 0}},

    {'deleteText': {'objectId': 'g3954eb5037f_0_11', 'textRange': {'type': 'ALL'}}},
    {'insertText': {'objectId': 'g3954eb5037f_0_11', 'text': 'Interacciones\n87\nvs 21\n', 'insertionIndex': 0}},

    # -------------------------------------------------------------
    # SLIDE 3: Audiencia Instagram (Reemplazar imagen g3230b16d3ec_0_21)
    # -------------------------------------------------------------
    {
        'replaceImage': {
            'imageObjectId': 'g3230b16d3ec_0_21',
            'url': get_url(audience_ig_id),
            'imageReplaceMethod': 'CENTER_INSIDE'
        }
    },

    # -------------------------------------------------------------
    # SLIDE 4: Estadísticas de Contenido Instagram
    # Contenidos 8 | Reels 2 | Posts 4 | Stories 2
    # Me gusta: 35 | Comentarios: 4 | Compartidos: 6 | Guardados: 1
    # Visitas al perfil: 2.510 vs 2.464
    # Alcance orgánico: 2.812 vs 724
    # Engagement: 14,8% vs 17,4%
    # -------------------------------------------------------------
    {'deleteText': {'objectId': 'g20e099fbbcf_0_164', 'textRange': {'type': 'ALL'}}},
    {'insertText': {'objectId': 'g20e099fbbcf_0_164', 'text': 'Reels 2\n', 'insertionIndex': 0}},

    {'deleteText': {'objectId': 'g20e099fbbcf_0_165', 'textRange': {'type': 'ALL'}}},
    {'insertText': {'objectId': 'g20e099fbbcf_0_165', 'text': 'Posts 4\n', 'insertionIndex': 0}},

    {'deleteText': {'objectId': 'g20e099fbbcf_0_180', 'textRange': {'type': 'ALL'}}},
    {'insertText': {'objectId': 'g20e099fbbcf_0_180', 'text': 'Me gusta 35\n', 'insertionIndex': 0}},

    {'deleteText': {'objectId': 'g20e099fbbcf_0_182', 'textRange': {'type': 'ALL'}}},
    {'insertText': {'objectId': 'g20e099fbbcf_0_182', 'text': 'Comentarios 4\n', 'insertionIndex': 0}},

    {'deleteText': {'objectId': 'g20e099fbbcf_0_184', 'textRange': {'type': 'ALL'}}},
    {'insertText': {'objectId': 'g20e099fbbcf_0_184', 'text': 'Compartidos 6\n', 'insertionIndex': 0}},

    {'deleteText': {'objectId': 'g20e099fbbcf_0_186', 'textRange': {'type': 'ALL'}}},
    {'insertText': {'objectId': 'g20e099fbbcf_0_186', 'text': 'Guardados 1\n', 'insertionIndex': 0}},

    {'deleteText': {'objectId': 'g20e099fbbcf_0_195', 'textRange': {'type': 'ALL'}}},
    {'insertText': {'objectId': 'g20e099fbbcf_0_195', 'text': 'Alcance orgánico 2.812\nvs 724\n', 'insertionIndex': 0}},

    # -------------------------------------------------------------
    # SLIDE 5: Contenido Destacado Instagram (Top 3)
    # Card 1 (Izquierda): Top 1 -> Pieza 02 (Reel Asesoramiento)
    # Views: 4.310 | Reach: 3.702 | Likes: 13 | Comm: 1 | Share: 5 | Save: 0
    # Card 2 (Centro): Top 2 -> Pieza 04 (Evitá comprar repuesto)
    # Views: 728 | Reach: 2.715 | Likes: 7 | Comm: 1 | Share: 0 | Save: 1
    # Card 3 (Derecha): Top 3 -> Pieza 01 (Radiadores de agua)
    # Views: 261 | Reach: 171 | Likes: 2 | Comm: 1 | Share: 0 | Save: 0
    # -------------------------------------------------------------
    # Card 1 (Izquierda)
    {
        'replaceImage': {
            'imageObjectId': 'g3f8cfbfabac_1_0',
            'url': get_url(img_pieza_02),
            'imageReplaceMethod': 'CENTER_INSIDE'
        }
    },
    {'deleteText': {'objectId': 'g20e099fbbcf_0_262', 'textRange': {'type': 'ALL'}}},
    {'insertText': {'objectId': 'g20e099fbbcf_0_262', 'text': '4.310\n', 'insertionIndex': 0}},
    {'deleteText': {'objectId': 'g20e099fbbcf_0_245', 'textRange': {'type': 'ALL'}}},
    {'insertText': {'objectId': 'g20e099fbbcf_0_245', 'text': '13\n', 'insertionIndex': 0}},
    {'deleteText': {'objectId': 'g20e099fbbcf_0_250', 'textRange': {'type': 'ALL'}}},
    {'insertText': {'objectId': 'g20e099fbbcf_0_250', 'text': '1\n', 'insertionIndex': 0}},
    {'deleteText': {'objectId': 'g20e099fbbcf_0_251', 'textRange': {'type': 'ALL'}}},
    {'insertText': {'objectId': 'g20e099fbbcf_0_251', 'text': '5\n', 'insertionIndex': 0}},
    {'deleteText': {'objectId': 'g20e099fbbcf_0_252', 'textRange': {'type': 'ALL'}}},
    {'insertText': {'objectId': 'g20e099fbbcf_0_252', 'text': '0\n', 'insertionIndex': 0}},

    # Card 2 (Centro)
    {
        'replaceImage': {
            'imageObjectId': 'g3f8cfbfabac_1_2',
            'url': get_url(img_pieza_04),
            'imageReplaceMethod': 'CENTER_INSIDE'
        }
    },
    {'deleteText': {'objectId': 'g20e099fbbcf_0_272', 'textRange': {'type': 'ALL'}}},
    {'insertText': {'objectId': 'g20e099fbbcf_0_272', 'text': '728\n', 'insertionIndex': 0}},
    {'deleteText': {'objectId': 'g20e099fbbcf_0_267', 'textRange': {'type': 'ALL'}}},
    {'insertText': {'objectId': 'g20e099fbbcf_0_267', 'text': '7\n', 'insertionIndex': 0}},
    {'deleteText': {'objectId': 'g20e099fbbcf_0_268', 'textRange': {'type': 'ALL'}}},
    {'insertText': {'objectId': 'g20e099fbbcf_0_268', 'text': '1\n', 'insertionIndex': 0}},
    {'deleteText': {'objectId': 'g20e099fbbcf_0_269', 'textRange': {'type': 'ALL'}}},
    {'insertText': {'objectId': 'g20e099fbbcf_0_269', 'text': '0\n', 'insertionIndex': 0}},
    {'deleteText': {'objectId': 'g20e099fbbcf_0_270', 'textRange': {'type': 'ALL'}}},
    {'insertText': {'objectId': 'g20e099fbbcf_0_270', 'text': '1\n', 'insertionIndex': 0}},

    # Card 3 (Derecha)
    {
        'replaceImage': {
            'imageObjectId': 'g3f8cfbfabac_1_1',
            'url': get_url(img_pieza_01),
            'imageReplaceMethod': 'CENTER_INSIDE'
        }
    },
    {'deleteText': {'objectId': 'g20e099fbbcf_0_282', 'textRange': {'type': 'ALL'}}},
    {'insertText': {'objectId': 'g20e099fbbcf_0_282', 'text': '261\n', 'insertionIndex': 0}},
    {'deleteText': {'objectId': 'g20e099fbbcf_0_277', 'textRange': {'type': 'ALL'}}},
    {'insertText': {'objectId': 'g20e099fbbcf_0_277', 'text': '2\n', 'insertionIndex': 0}},
    {'deleteText': {'objectId': 'g20e099fbbcf_0_278', 'textRange': {'type': 'ALL'}}},
    {'insertText': {'objectId': 'g20e099fbbcf_0_278', 'text': '1\n', 'insertionIndex': 0}},
    {'deleteText': {'objectId': 'g20e099fbbcf_0_279', 'textRange': {'type': 'ALL'}}},
    {'insertText': {'objectId': 'g20e099fbbcf_0_279', 'text': '0\n', 'insertionIndex': 0}},
    {'deleteText': {'objectId': 'g20e099fbbcf_0_280', 'textRange': {'type': 'ALL'}}},
    {'insertText': {'objectId': 'g20e099fbbcf_0_280', 'text': '0\n', 'insertionIndex': 0}},

    # -------------------------------------------------------------
    # SLIDE 6: Contenido Destacado Instagram (Reel Secundario - Embragues Pieza 08)
    # Views: 133 | Likes: 4
    # -------------------------------------------------------------
    {
        'replaceImage': {
            'imageObjectId': 'g3f8cfbfabac_1_4',
            'url': get_url(img_pieza_08),
            'imageReplaceMethod': 'CENTER_INSIDE'
        }
    },
    {'deleteText': {'objectId': 'g3c61efb14b6_0_7', 'textRange': {'type': 'ALL'}}},
    {'insertText': {'objectId': 'g3c61efb14b6_0_7', 'text': '133\n', 'insertionIndex': 0}},
    {'deleteText': {'objectId': 'g3c61efb14b6_0_6', 'textRange': {'type': 'ALL'}}},
    {'insertText': {'objectId': 'g3c61efb14b6_0_6', 'text': '4\n', 'insertionIndex': 0}},

    # -------------------------------------------------------------
    # SLIDE 7: Resumen Facebook
    # Público: 7.886 (+38 netos ganados en oct)
    # Alcance: 106.718 (99% de anuncios) vs 83.250
    # Interacciones: 117 vs 12
    # -------------------------------------------------------------
    {'deleteText': {'objectId': 'g20e099fbbcf_0_386', 'textRange': {'type': 'ALL'}}},
    {'insertText': {'objectId': 'g20e099fbbcf_0_386', 'text': 'Público\n7.886\n39 follows\n1 unfollows\n', 'insertionIndex': 0}},

    {'deleteText': {'objectId': 'g20e099fbbcf_0_387', 'textRange': {'type': 'ALL'}}},
    {'insertText': {'objectId': 'g20e099fbbcf_0_387', 'text': 'Alcance\n106.718\n(99% de anuncios)\nvs 83.250\n', 'insertionIndex': 0}},

    {'deleteText': {'objectId': 'g20e099fbbcf_0_388', 'textRange': {'type': 'ALL'}}},
    {'insertText': {'objectId': 'g20e099fbbcf_0_388', 'text': 'Interacciones\n117\nvs 12\n', 'insertionIndex': 0}},

    # -------------------------------------------------------------
    # SLIDE 8: Audiencia Facebook (Reemplazar imagen g3230b16d3ec_0_2)
    # -------------------------------------------------------------
    {
        'replaceImage': {
            'imageObjectId': 'g3230b16d3ec_0_2',
            'url': get_url(audience_fb_id),
            'imageReplaceMethod': 'CENTER_INSIDE'
        }
    },

    # -------------------------------------------------------------
    # SLIDE 9: Estadísticas de Contenido Facebook
    # Contenidos 12 | Reels 2 | Posts 4 | Stories 6
    # Vistas orgánicas: 1.383 vs 494
    # Interacciones con enlaces: 112
    # -------------------------------------------------------------
    {'deleteText': {'objectId': 'g20e099fbbcf_0_201', 'textRange': {'type': 'ALL'}}},
    {'insertText': {'objectId': 'g20e099fbbcf_0_201', 'text': 'Contenidos 12\n', 'insertionIndex': 0}},

    {'deleteText': {'objectId': 'g20e099fbbcf_0_202', 'textRange': {'type': 'ALL'}}},
    {'insertText': {'objectId': 'g20e099fbbcf_0_202', 'text': 'Reels 2\n', 'insertionIndex': 0}},

    {'deleteText': {'objectId': 'g20e099fbbcf_0_203', 'textRange': {'type': 'ALL'}}},
    {'insertText': {'objectId': 'g20e099fbbcf_0_203', 'text': 'Posts 4\n', 'insertionIndex': 0}},

    {'deleteText': {'objectId': 'g20e099fbbcf_0_204', 'textRange': {'type': 'ALL'}}},
    {'insertText': {'objectId': 'g20e099fbbcf_0_204', 'text': 'Stories 6\n', 'insertionIndex': 0}},

    {'deleteText': {'objectId': 'g20e099fbbcf_0_223', 'textRange': {'type': 'ALL'}}},
    {'insertText': {'objectId': 'g20e099fbbcf_0_223', 'text': 'Vistas orgánicas 1.383\nvs 494\n', 'insertionIndex': 0}},

    # -------------------------------------------------------------
    # SLIDE 10: Contenido Destacado Facebook
    # Pieza líder: Pieza 08 (Embragues): 316 views, 1 like, 0 comments
    # -------------------------------------------------------------
    {
        'replaceImage': {
            'imageObjectId': 'g3f8cfbfabac_1_3',
            'url': get_url(img_pieza_08),
            'imageReplaceMethod': 'CENTER_INSIDE'
        }
    },
    {'deleteText': {'objectId': 'g33d789805f0_0_6', 'textRange': {'type': 'ALL'}}},
    {'insertText': {'objectId': 'g33d789805f0_0_6', 'text': '316\n', 'insertionIndex': 0}},

    {'deleteText': {'objectId': 'g3a0a923bcb9_0_4', 'textRange': {'type': 'ALL'}}},
    {'insertText': {'objectId': 'g3a0a923bcb9_0_4', 'text': '1\n', 'insertionIndex': 0}},

    {'deleteText': {'objectId': 'g33d789805f0_0_3', 'textRange': {'type': 'ALL'}}},
    {'insertText': {'objectId': 'g33d789805f0_0_3', 'text': '0\n', 'insertionIndex': 0}},
]

print(f"Ejecutando batchUpdate con {len(requests)} operaciones...")
res = slides_service.presentations().batchUpdate(presentationId=pres_id, body={'requests': requests}).execute()
print("¡Actualización completada exitosamente!")
