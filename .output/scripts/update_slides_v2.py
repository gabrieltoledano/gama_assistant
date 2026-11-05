import json, sys
from auth_google import get_slides_service

sys.stdout.reconfigure(encoding='utf-8')

slides = get_slides_service()
pres_id = '17YLNh4oFEy-HY3J8ijlc_aRXhBrYU8ZQtzelnv9YdIQ'

# ID de imágenes de Drive
# Pieza 01 v002: 1naPMtIrXOoZzB-pciX-QApYQtfYcwm_U
# Pieza 02 v002:
#   Slide 1: 1L7u3zFpTCcW9rXZKGAR0hAn9CsRwOiCc
#   Slide 2: 1gVMg6KSSm-ecSE_u3e1D39MukIhcSwfD
#   Slide 3: 1TC4-518u6j6Qoilj5ApherCHnxJUQ0pz
# Pieza 05 v002:
#   Slide 1: 1mShk4ATgMeovxQsmu3DplXTNb7gHuHy7
#   Slide 2: 1NhvcgpM_gDF0TI7DG-Y83iqrTBUfyzmS
#   Slide 3: 1j4sXQedQM0cXIggpwmjB6xEyUT5wLur0
# Pieza 06 v001 (encuesta): 1fzfzZ-0qbYznZjMUqSHiQJyzmyPWB0u8

def get_url(fid):
    return f"https://lh3.googleusercontent.com/d/{fid}"

requests = []

# 1. Slide 2 (Overview):
# ov_img_r1_0 (Pieza 01) -> 1naPMtIrXOoZzB-pciX-QApYQtfYcwm_U
requests.append({
    'replaceImage': {
        'imageObjectId': 'ov_img_r1_0',
        'imageReplaceMethod': 'CENTER_INSIDE',
        'url': get_url('1naPMtIrXOoZzB-pciX-QApYQtfYcwm_U')
    }
})
# ov_img_r1_1 (Pieza 02) -> 1L7u3zFpTCcW9rXZKGAR0hAn9CsRwOiCc
requests.append({
    'replaceImage': {
        'imageObjectId': 'ov_img_r1_1',
        'imageReplaceMethod': 'CENTER_INSIDE',
        'url': get_url('1L7u3zFpTCcW9rXZKGAR0hAn9CsRwOiCc')
    }
})
# ov_img_r2_0 (Pieza 06 - Encuesta) -> 1fzfzZ-0qbYznZjMUqSHiQJyzmyPWB0u8
requests.append({
    'replaceImage': {
        'imageObjectId': 'ov_img_r2_0',
        'imageReplaceMethod': 'CENTER_INSIDE',
        'url': get_url('1fzfzZ-0qbYznZjMUqSHiQJyzmyPWB0u8')
    }
})

# 2. Slide 3 (Pieza 01): img_p_01_0 -> 1naPMtIrXOoZzB-pciX-QApYQtfYcwm_U
requests.append({
    'replaceImage': {
        'imageObjectId': 'img_p_01_0',
        'imageReplaceMethod': 'CENTER_INSIDE',
        'url': get_url('1naPMtIrXOoZzB-pciX-QApYQtfYcwm_U')
    }
})

# 3. Slide 4 (Pieza 02 Carrusel):
# img_p_02_0 -> 1L7u3zFpTCcW9rXZKGAR0hAn9CsRwOiCc (Placa 1 actualizada)
# img_p_02_1 -> 1gVMg6KSSm-ecSE_u3e1D39MukIhcSwfD (Placa 2)
# img_p_02_2 -> 1TC4-518u6j6Qoilj5ApherCHnxJUQ0pz (Placa 3)
requests.append({
    'replaceImage': {
        'imageObjectId': 'img_p_02_0',
        'imageReplaceMethod': 'CENTER_INSIDE',
        'url': get_url('1L7u3zFpTCcW9rXZKGAR0hAn9CsRwOiCc')
    }
})
requests.append({
    'replaceImage': {
        'imageObjectId': 'img_p_02_1',
        'imageReplaceMethod': 'CENTER_INSIDE',
        'url': get_url('1gVMg6KSSm-ecSE_u3e1D39MukIhcSwfD')
    }
})
requests.append({
    'replaceImage': {
        'imageObjectId': 'img_p_02_2',
        'imageReplaceMethod': 'CENTER_INSIDE',
        'url': get_url('1TC4-518u6j6Qoilj5ApherCHnxJUQ0pz')
    }
})

# 4. Slide 7 (Pieza 05 Carrusel):
# img_p_05_0 -> 1mShk4ATgMeovxQsmu3DplXTNb7gHuHy7 (Placa 1)
# img_p_05_1 -> 1NhvcgpM_gDF0TI7DG-Y83iqrTBUfyzmS (Placa 2)
# img_p_05_2 -> 1j4sXQedQM0cXIggpwmjB6xEyUT5wLur0 (Placa 3)
requests.append({
    'replaceImage': {
        'imageObjectId': 'img_p_05_0',
        'imageReplaceMethod': 'CENTER_INSIDE',
        'url': get_url('1mShk4ATgMeovxQsmu3DplXTNb7gHuHy7')
    }
})
requests.append({
    'replaceImage': {
        'imageObjectId': 'img_p_05_1',
        'imageReplaceMethod': 'CENTER_INSIDE',
        'url': get_url('1NhvcgpM_gDF0TI7DG-Y83iqrTBUfyzmS')
    }
})
requests.append({
    'replaceImage': {
        'imageObjectId': 'img_p_05_2',
        'imageReplaceMethod': 'CENTER_INSIDE',
        'url': get_url('1j4sXQedQM0cXIggpwmjB6xEyUT5wLur0')
    }
})

# 5. Slide 8 (Pieza 06 Story con Encuesta):
# g3f9dd4bf961_1_0 -> 1fzfzZ-0qbYznZjMUqSHiQJyzmyPWB0u8
requests.append({
    'replaceImage': {
        'imageObjectId': 'g3f9dd4bf961_1_0',
        'imageReplaceMethod': 'CENTER_INSIDE',
        'url': get_url('1fzfzZ-0qbYznZjMUqSHiQJyzmyPWB0u8')
    }
})

print(f"Ejecutando batchUpdate con {len(requests)} operaciones replaceImage...")
res = slides.presentations().batchUpdate(presentationId=pres_id, body={'requests': requests}).execute()
print("¡Actualización completada exitosamente!")
