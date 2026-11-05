import pytesseract
from PIL import Image

for name in ['Publico_Facebook.png', 'Publico_Instagram.png']:
    img_path = f'w:/gama_assistant/.output/Marketing/Rapa/assets/2026-10/{name}'
    try:
        text = pytesseract.image_to_string(Image.open(img_path))
        print(f"=== OCR: {name} ===")
        print(text[:400])
    except Exception as e:
        print(f"Error OCR en {name}: {e}")

