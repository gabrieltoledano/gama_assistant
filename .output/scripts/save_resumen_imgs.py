from PIL import Image
import shutil

fb_art = 'C:/Users/gt/.gemini/antigravity/brain/d74c1398-786f-445b-8dd1-a8280bcbc0e3/.user_uploaded/media_1793855600670_77263624.png'
ig_art = 'C:/Users/gt/.gemini/antigravity/brain/d74c1398-786f-445b-8dd1-a8280bcbc0e3/.user_uploaded/media_1793855656535_cc470e4c.png'

shutil.copy(fb_art, 'w:/gama_assistant/.output/Marketing/Rapa/assets/2026-10/Resumen_Facebook.png')
shutil.copy(ig_art, 'w:/gama_assistant/.output/Marketing/Rapa/assets/2026-10/Resumen_Instagram.png')
print("Guardadas capturas de resumen en assets/2026-10")

