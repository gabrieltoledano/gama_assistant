import os
from PIL import Image

# En Septiembre las imágenes en Drive fueron:
# Público.png y Público_IG.png
# Vamos a ver la relación de aspecto de las de Septiembre:
sep_fb = Image.open('w:/gama_assistant/.output/Marketing/Rapa/assets/2026-09/Público.png')
sep_ig = Image.open('w:/gama_assistant/.output/Marketing/Rapa/assets/2026-09/Público_IG.png')
print(f"Septiembre FB Size: {sep_fb.size}")
print(f"Septiembre IG Size: {sep_ig.size}")

