import os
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
    
    # Anti-Malware
    page.goto('https://gamalabs.net/elfrances/wp-admin/admin.php?page=GOTMLS-settings')
    page.wait_for_load_state('networkidle')
    
    # Cerrar popup
    try:
        page.evaluate("document.querySelectorAll('.wp-pointer').forEach(el => el.remove());")
    except Exception:
        pass
        
    # Hacer clic en WP_Core
    print('Clicking WP_Core...')
    page.evaluate("gotmls_Scan('WP_Core');")
    page.wait_for_timeout(6000)
    
    page.screenshot(path=os.path.join(evidencias_dir, '06_seguridad_gotmls_final.png'))
    print('Clean GotMLS screenshot saved.')
    browser.close()

