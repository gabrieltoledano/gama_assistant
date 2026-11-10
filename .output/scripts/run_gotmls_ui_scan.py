import os
from playwright.sync_api import sync_playwright

evidencias_dir = r'w:\gama_assistant\.output\Mantenimientos\evidencias\Membranas_el_Frances'

with sync_playwright() as p:
    browser = p.chromium.launch(headless=True)
    context = browser.new_context(user_agent='curl/8.5.0 Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36', viewport={'width': 1280, 'height': 850})
    page = context.new_page()
    
    # Login WP-Admin
    page.goto('https://gamalabs.net/elfrances/wp-login.php')
    page.fill('#user_login', 'frances_admin')
    page.fill('#user_pass', 'q&ODSrO1244')
    page.click('#wp-submit')
    page.wait_for_load_state('networkidle')
    
    # 1. En GotMLS: hacer clic en Escaneo Rápido de Core / Plugins
    print('Executing GotMLS Quick Scan in browser...')
    page.goto('https://gamalabs.net/elfrances/wp-admin/admin.php?page=GOTMLS-settings')
    page.wait_for_load_state('networkidle')
    
    # Descartar banners flotantes si existen
    try:
        page.click('button:has-text("Descartar")', timeout=2000)
    except Exception:
        pass

    # Disparar 'Escaneo Rápido: WP_Core'
    try:
        btn_scan = page.query_selector('a:has-text("WP_Core"), button:has-text("WP_Core")')
        if btn_scan:
            btn_scan.click()
            print('Clicked WP_Core scan button')
            page.wait_for_timeout(5000)
    except Exception as e:
        print('GotMLS click error:', e)
        
    page.screenshot(path=os.path.join(evidencias_dir, '06_seguridad_gotmls_final.png'))
    print('GotMLS final screenshot saved.')
    
    browser.close()

