import json
from auth_google import get_slides_service

slides_service = get_slides_service()

pres_id = '10BiiEPQii2AJcyubvye6FhL0fEkfI3PQsPoj6YwcL8o'

# IDs de Drive
pub_fb_id = '1CiCpm6RhpU6AQG3o7fgoptqrWqP7RJSl'
pub_ig_id = '1qFF6jOvz8mqK3IKjtPoeJcBLLFUMUnzt'

img_motores_man = '1naPMtIrXOoZzB-pciX-QApYQtfYcwm_U'
img_semiarmado = '1L7u3zFpTCcW9rXZKGAR0hAn9CsRwOiCc'
img_primavera = '1j4sXQedQM0cXIggpwmjB6xEyUT5wLur0'
img_embrague = '16ReD06C_mpJ2i-vvtvgsOv79ei2SXG3J'
img_envio = '1fzfzZ-0qbYznZjMUqSHiQJyzmyPWB0u8'

def get_url(drive_id):
    return f'https://lh3.googleusercontent.com/d/{drive_id}'

requests = [
    # 1. Reemplazos globales de fecha
    {
        'replaceAllText': {
            'replaceText': 'Septiembre 2026',
            'containsText': {'text': 'Agosto 2026', 'matchCase': True}
        }
    },
    {
        'replaceAllText': {
            'replaceText': 'Septiembre',
            'containsText': {'text': 'Agosto', 'matchCase': True}
        }
    },

    # 2. Slide 2: Resumen Instagram
    # Shape g3954eb5037f_0_9: Público | 2.969 | 61 follows | 14 unfollows -> 2.981 | 26 follows | 14 unfollows
    {
        'deleteText': {'objectId': 'g3954eb5037f_0_9', 'textRange': {'type': 'ALL'}}
    },
    {
        'insertText': {'objectId': 'g3954eb5037f_0_9', 'text': 'Público\n2.981\n26 follows\n14 unfollows\n', 'insertionIndex': 0}
    },
    # Shape g3954eb5037f_0_10: Alcance 53.520 (99% de anuncios) vs 20.065 -> 153.300 | vs 53.520
    {
        'deleteText': {'objectId': 'g3954eb5037f_0_10', 'textRange': {'type': 'ALL'}}
    },
    {
        'insertText': {'objectId': 'g3954eb5037f_0_10', 'text': 'Alcance\n153.300\n(99% de anuncios)\nvs 53.520\n', 'insertionIndex': 0}
    },
    # Shape g3954eb5037f_0_11: Interacciones 97 vs 64 -> 21 vs 97
    {
        'deleteText': {'objectId': 'g3954eb5037f_0_11', 'textRange': {'type': 'ALL'}}
    },
    {
        'insertText': {'objectId': 'g3954eb5037f_0_11', 'text': 'Interacciones\n21\nvs 97\n', 'insertionIndex': 0}
    },

    # 3. Slide 3: Demografía Instagram (Reemplazar gráfico por captura de IG)
    {
        'replaceImage': {
            'imageObjectId': 'g3230b16d3ec_0_21',
            'url': get_url(pub_ig_id),
            'imageReplaceMethod': 'CENTER_INSIDE'
        }
    },

    # 4. Slide 4: Estadísticas Instagram
    {'deleteText': {'objectId': 'g20e099fbbcf_0_163', 'textRange': {'type': 'ALL'}}},
    {'insertText': {'objectId': 'g20e099fbbcf_0_163', 'text': 'Contenidos 6\n', 'insertionIndex': 0}},
    {'deleteText': {'objectId': 'g20e099fbbcf_0_165', 'textRange': {'type': 'ALL'}}},
    {'insertText': {'objectId': 'g20e099fbbcf_0_165', 'text': 'Posts 6\n', 'insertionIndex': 0}},
    {'deleteText': {'objectId': 'g20e099fbbcf_0_166', 'textRange': {'type': 'ALL'}}},
    {'insertText': {'objectId': 'g20e099fbbcf_0_166', 'text': 'Stories 0\n', 'insertionIndex': 0}},
    {'deleteText': {'objectId': 'g20e099fbbcf_0_180', 'textRange': {'type': 'ALL'}}},
    {'insertText': {'objectId': 'g20e099fbbcf_0_180', 'text': 'Me gusta 11\n', 'insertionIndex': 0}},
    {'deleteText': {'objectId': 'g20e099fbbcf_0_182', 'textRange': {'type': 'ALL'}}},
    {'insertText': {'objectId': 'g20e099fbbcf_0_182', 'text': 'Comentarios 6\n', 'insertionIndex': 0}},
    {'deleteText': {'objectId': 'g20e099fbbcf_0_184', 'textRange': {'type': 'ALL'}}},
    {'insertText': {'objectId': 'g20e099fbbcf_0_184', 'text': 'Compartidos 3\n', 'insertionIndex': 0}},
    {'deleteText': {'objectId': 'g20e099fbbcf_0_185', 'textRange': {'type': 'ALL'}}},
    {'insertText': {'objectId': 'g20e099fbbcf_0_185', 'text': 'Engagement 17,4%\nvs 18,9%\n', 'insertionIndex': 0}},
    {'deleteText': {'objectId': 'g20e099fbbcf_0_186', 'textRange': {'type': 'ALL'}}},
    {'insertText': {'objectId': 'g20e099fbbcf_0_186', 'text': 'Guardados 0\n', 'insertionIndex': 0}},
    {'deleteText': {'objectId': 'g20e099fbbcf_0_187', 'textRange': {'type': 'ALL'}}},
    {'insertText': {'objectId': 'g20e099fbbcf_0_187', 'text': 'Toques en enlaces 49\n', 'insertionIndex': 0}},
    {'deleteText': {'objectId': 'g20e099fbbcf_0_195', 'textRange': {'type': 'ALL'}}},
    {'insertText': {'objectId': 'g20e099fbbcf_0_195', 'text': 'Alcance orgánico 677\nvs 513\n', 'insertionIndex': 0}},

    # 5. Slide 5: Contenido Destacado Instagram
    # Card 1 (Izquierda): Motor Semiarmado
    {
        'replaceImage': {
            'imageObjectId': 'g3f8cfbfabac_1_0',
            'url': get_url(img_semiarmado),
            'imageReplaceMethod': 'CENTER_INSIDE'
        }
    },
    {'deleteText': {'objectId': 'g20e099fbbcf_0_262', 'textRange': {'type': 'ALL'}}},
    {'insertText': {'objectId': 'g20e099fbbcf_0_262', 'text': '329\n', 'insertionIndex': 0}},
    {'deleteText': {'objectId': 'g20e099fbbcf_0_245', 'textRange': {'type': 'ALL'}}},
    {'insertText': {'objectId': 'g20e099fbbcf_0_245', 'text': '4\n', 'insertionIndex': 0}},
    {'deleteText': {'objectId': 'g20e099fbbcf_0_250', 'textRange': {'type': 'ALL'}}},
    {'insertText': {'objectId': 'g20e099fbbcf_0_250', 'text': '0\n', 'insertionIndex': 0}},
    {'deleteText': {'objectId': 'g20e099fbbcf_0_251', 'textRange': {'type': 'ALL'}}},
    {'insertText': {'objectId': 'g20e099fbbcf_0_251', 'text': '3\n', 'insertionIndex': 0}},
    {'deleteText': {'objectId': 'g20e099fbbcf_0_252', 'textRange': {'type': 'ALL'}}},
    {'insertText': {'objectId': 'g20e099fbbcf_0_252', 'text': '0\n', 'insertionIndex': 0}},

    # Card 2 (Centro): Motores MAN
    {
        'replaceImage': {
            'imageObjectId': 'g3f8cfbfabac_1_2',
            'url': get_url(img_motores_man),
            'imageReplaceMethod': 'CENTER_INSIDE'
        }
    },
    {'deleteText': {'objectId': 'g20e099fbbcf_0_272', 'textRange': {'type': 'ALL'}}},
    {'insertText': {'objectId': 'g20e099fbbcf_0_272', 'text': '255\n', 'insertionIndex': 0}},
    {'deleteText': {'objectId': 'g20e099fbbcf_0_267', 'textRange': {'type': 'ALL'}}},
    {'insertText': {'objectId': 'g20e099fbbcf_0_267', 'text': '2\n', 'insertionIndex': 0}},
    {'deleteText': {'objectId': 'g20e099fbbcf_0_268', 'textRange': {'type': 'ALL'}}},
    {'insertText': {'objectId': 'g20e099fbbcf_0_268', 'text': '2\n', 'insertionIndex': 0}},
    {'deleteText': {'objectId': 'g20e099fbbcf_0_269', 'textRange': {'type': 'ALL'}}},
    {'insertText': {'objectId': 'g20e099fbbcf_0_269', 'text': '0\n', 'insertionIndex': 0}},
    {'deleteText': {'objectId': 'g20e099fbbcf_0_270', 'textRange': {'type': 'ALL'}}},
    {'insertText': {'objectId': 'g20e099fbbcf_0_270', 'text': '0\n', 'insertionIndex': 0}},

    # Card 3 (Derecha): Primavera en ruta
    {
        'replaceImage': {
            'imageObjectId': 'g3f8cfbfabac_1_1',
            'url': get_url(img_primavera),
            'imageReplaceMethod': 'CENTER_INSIDE'
        }
    },
    {'deleteText': {'objectId': 'g20e099fbbcf_0_282', 'textRange': {'type': 'ALL'}}},
    {'insertText': {'objectId': 'g20e099fbbcf_0_282', 'text': '244\n', 'insertionIndex': 0}},
    {'deleteText': {'objectId': 'g20e099fbbcf_0_277', 'textRange': {'type': 'ALL'}}},
    {'insertText': {'objectId': 'g20e099fbbcf_0_277', 'text': '2\n', 'insertionIndex': 0}},
    {'deleteText': {'objectId': 'g20e099fbbcf_0_278', 'textRange': {'type': 'ALL'}}},
    {'insertText': {'objectId': 'g20e099fbbcf_0_278', 'text': '0\n', 'insertionIndex': 0}},
    {'deleteText': {'objectId': 'g20e099fbbcf_0_279', 'textRange': {'type': 'ALL'}}},
    {'insertText': {'objectId': 'g20e099fbbcf_0_279', 'text': '0\n', 'insertionIndex': 0}},
    {'deleteText': {'objectId': 'g20e099fbbcf_0_280', 'textRange': {'type': 'ALL'}}},
    {'insertText': {'objectId': 'g20e099fbbcf_0_280', 'text': '0\n', 'insertionIndex': 0}},

    # 6. Slide 6: Contenido Destacado Instagram (Embragues)
    {
        'replaceImage': {
            'imageObjectId': 'g3f8cfbfabac_1_4',
            'url': get_url(img_embrague),
            'imageReplaceMethod': 'CENTER_INSIDE'
        }
    },
    {'deleteText': {'objectId': 'g3c61efb14b6_0_7', 'textRange': {'type': 'ALL'}}},
    {'insertText': {'objectId': 'g3c61efb14b6_0_7', 'text': '203\n', 'insertionIndex': 0}},
    {'deleteText': {'objectId': 'g3c61efb14b6_0_6', 'textRange': {'type': 'ALL'}}},
    {'insertText': {'objectId': 'g3c61efb14b6_0_6', 'text': '1\n', 'insertionIndex': 0}},

    # 7. Slide 7: Resumen Facebook
    {
        'deleteText': {'objectId': 'g20e099fbbcf_0_386', 'textRange': {'type': 'ALL'}}
    },
    {
        'insertText': {'objectId': 'g20e099fbbcf_0_386', 'text': 'Público\n7.848\n30 follows\n1 unfollows\n', 'insertionIndex': 0}
    },
    {
        'deleteText': {'objectId': 'g20e099fbbcf_0_387', 'textRange': {'type': 'ALL'}}
    },
    {
        'insertText': {'objectId': 'g20e099fbbcf_0_387', 'text': 'Alcance\n83.250\n(99% de anuncios)\nvs 96.494\n', 'insertionIndex': 0}
    },
    {
        'deleteText': {'objectId': 'g20e099fbbcf_0_388', 'textRange': {'type': 'ALL'}}
    },
    {
        'insertText': {'objectId': 'g20e099fbbcf_0_388', 'text': 'Interacciones\n12\nvs 62\n', 'insertionIndex': 0}
    },

    # 8. Slide 8: Demografía Facebook (Reemplazar gráfico por captura de FB)
    {
        'replaceImage': {
            'imageObjectId': 'g3230b16d3ec_0_3',
            'url': get_url(pub_fb_id),
            'imageReplaceMethod': 'CENTER_INSIDE'
        }
    },

    # 9. Slide 9: Estadísticas Facebook
    {'deleteText': {'objectId': 'g20e099fbbcf_0_201', 'textRange': {'type': 'ALL'}}},
    {'insertText': {'objectId': 'g20e099fbbcf_0_201', 'text': 'Contenidos 6\n', 'insertionIndex': 0}},
    {'deleteText': {'objectId': 'g20e099fbbcf_0_203', 'textRange': {'type': 'ALL'}}},
    {'insertText': {'objectId': 'g20e099fbbcf_0_203', 'text': 'Posts 6\n', 'insertionIndex': 0}},
    {'deleteText': {'objectId': 'g20e099fbbcf_0_204', 'textRange': {'type': 'ALL'}}},
    {'insertText': {'objectId': 'g20e099fbbcf_0_204', 'text': 'Stories 0\n', 'insertionIndex': 0}},
    {'deleteText': {'objectId': 'g20e099fbbcf_0_210', 'textRange': {'type': 'ALL'}}},
    {'insertText': {'objectId': 'g20e099fbbcf_0_210', 'text': 'Me gusta 1\n', 'insertionIndex': 0}},
    {'deleteText': {'objectId': 'g20e099fbbcf_0_211', 'textRange': {'type': 'ALL'}}},
    {'insertText': {'objectId': 'g20e099fbbcf_0_211', 'text': 'Comentarios 0\n', 'insertionIndex': 0}},
    {'deleteText': {'objectId': 'g20e099fbbcf_0_212', 'textRange': {'type': 'ALL'}}},
    {'insertText': {'objectId': 'g20e099fbbcf_0_212', 'text': 'Compartidos 5\n', 'insertionIndex': 0}},
    {'deleteText': {'objectId': 'g20e099fbbcf_0_213', 'textRange': {'type': 'ALL'}}},
    {'insertText': {'objectId': 'g20e099fbbcf_0_213', 'text': 'Engagement 4,2%\nvs 7%\n', 'insertionIndex': 0}},
    {'deleteText': {'objectId': 'g20e099fbbcf_0_215', 'textRange': {'type': 'ALL'}}},
    {'insertText': {'objectId': 'g20e099fbbcf_0_215', 'text': 'Toques en enlaces 3\n', 'insertionIndex': 0}},
    {'deleteText': {'objectId': 'g20e099fbbcf_0_223', 'textRange': {'type': 'ALL'}}},
    {'insertText': {'objectId': 'g20e099fbbcf_0_223', 'text': 'Vistas orgánicas 441\nvs 721\n', 'insertionIndex': 0}},

    # 10. Slide 10: Contenido Destacado Facebook
    {
        'replaceImage': {
            'imageObjectId': 'g3f8cfbfabac_1_3',
            'url': get_url(img_semiarmado),
            'imageReplaceMethod': 'CENTER_INSIDE'
        }
    },
    {'deleteText': {'objectId': 'g33d789805f0_0_6', 'textRange': {'type': 'ALL'}}},
    {'insertText': {'objectId': 'g33d789805f0_0_6', 'text': '89\n', 'insertionIndex': 0}},
    {'deleteText': {'objectId': 'g3a0a923bcb9_0_4', 'textRange': {'type': 'ALL'}}},
    {'insertText': {'objectId': 'g3a0a923bcb9_0_4', 'text': '1\n', 'insertionIndex': 0}},
    {'deleteText': {'objectId': 'g33d789805f0_0_3', 'textRange': {'type': 'ALL'}}},
    {'insertText': {'objectId': 'g33d789805f0_0_3', 'text': '0\n', 'insertionIndex': 0}},
    {'deleteText': {'objectId': 'g33d789805f0_0_4', 'textRange': {'type': 'ALL'}}},
    {'insertText': {'objectId': 'g33d789805f0_0_4', 'text': '1\n', 'insertionIndex': 0}},
]

print(f"Ejecutando {len(requests)} actualizaciones en lote...")
res = slides_service.presentations().batchUpdate(
    presentationId=pres_id,
    body={'requests': requests}
).execute()

print("¡Actualización exitosa!")
print(f"Presentación final lista: https://docs.google.com/presentation/d/{pres_id}/edit")
