import os
import time
from playwright.sync_api import sync_playwright

evidencias_dir = r'w:\gama_assistant\.output\Mantenimientos\evidencias\Membranas_el_Frances'

with sync_playwright() as p:
    browser = p.chromium.launch(headless=True)
    context = browser.new_context(user_agent='curl/8.5.0 Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36', viewport={'width': 1280, 'height': 850})
    page = context.new_page()
    
    # Login
    page.goto('https://gamalabs.net/elfrances/wp-login.php')
    page.fill('#user_login', 'frances_admin')
    page.fill('#user_pass', 'q&ODSrO1244')
    page.click('#wp-submit')
    page.wait_for_load_state('networkidle')
    
    # Ir a GotMLS y esperar a que complete el 100%
    page.goto('https://gamalabs.net/elfrances/wp-admin/admin.php?page=GOTMLS-settings')
    page.wait_for_load_state('networkidle')
    
    # Esperar unos segundos a que termine el escaneo
    for i in range(12):
        text = page.inner_text('body')
        if '100%' in text or 'Finished' in text or 'completado' in text.lower():
            print('Scan 100% complete!')
            break
        print(f'Waiting scan progress... ({i+1}/12)')
        page.wait_for_timeout(3000)
        
    page.screenshot(path=os.path.join(evidencias_dir, '06_seguridad_gotmls_final.png'))
    print('Final scan screenshot saved.')
    browser.close()

