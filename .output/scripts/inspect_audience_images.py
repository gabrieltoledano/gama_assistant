import os
from PIL import Image

fb_path = 'w:/gama_assistant/.output/Marketing/Rapa/assets/2026-10/Publico_Facebook.png'
ig_path = 'w:/gama_assistant/.output/Marketing/Rapa/assets/2026-10/Publico_Instagram.png'

fb_img = Image.open(fb_path)
ig_img = Image.open(ig_path)

print(f"Facebook image size: {fb_img.size}")
print(f"Instagram image size: {ig_img.size}")

