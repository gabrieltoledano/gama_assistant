from PIL import Image

fb_img = Image.open('w:/gama_assistant/.output/Marketing/Rapa/assets/2026-10/Publico_Facebook.png')
ig_img = Image.open('w:/gama_assistant/.output/Marketing/Rapa/assets/2026-10/Publico_Instagram.png')

print(f"FB Size: {fb_img.size}")
print(f"IG Size: {ig_img.size}")

