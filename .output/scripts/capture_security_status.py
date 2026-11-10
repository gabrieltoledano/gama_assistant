import os
from playwright.sync_api import sync_playwright

evidencias_dir = r'w:\gama_assistant\.output\Mantenimientos\evidencias\Membranas_el_Frances'
os.makedirs(evidencias_dir, exist_ok=True)

with sync_playwright() as p:
    browser = p.chromium.launch(headless=True)
    context = browser.new_context(user_agent='curl/8.5.0 Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36', viewport={'width': 1280, 'height': 850})
    page = context.new_page()
    
    # Login WP-Admin
    print('Logging in...')
    page.goto('https://gamalabs.net/elfrances/wp-login.php')
    page.fill('#user_login', 'frances_admin')
    page.fill('#user_pass', 'q&ODSrO1244')
    page.click('#wp-submit')
    page.wait_for_load_state('networkidle')
    print('Logged in. Current URL:', page.url)
    
    # Wordfence Scan page
    print('Visiting Wordfence Scan...')
    page.goto('https://gamalabs.net/elfrances/wp-admin/admin.php?page=WordfenceScan')
    page.wait_for_load_state('networkidle')
    page.wait_for_timeout(3000)
    page.screenshot(path=os.path.join(evidencias_dir, '06_wordfence.png'))
    print('Wordfence screenshot saved.')
    
    # GotMLS page
    print('Visiting GotMLS...')
    page.goto('https://gamalabs.net/elfrances/wp-admin/admin.php?page=GOTMLS-settings')
    page.wait_for_load_state('networkidle')
    page.wait_for_timeout(3000)
    page.screenshot(path=os.path.join(evidencias_dir, '07_gotmls.png'))
    print('GotMLS screenshot saved.')
    
    # Extraer texto de la pantalla de Wordfence
    page.goto('https://gamalabs.net/elfrances/wp-admin/admin.php?page=WordfenceScan')
    page.wait_for_load_state('networkidle')
    wf_text = page.inner_text('body')
    print('--- WORDFENCE TEXT PREVIEW ---')
    print('\n'.join([line for line in wf_text.splitlines() if any(k in line.lower() for k in ['scan', 'issue', 'complete', 'malware', 'threat', 'escaneo', 'problema'])][:20]))
    
    browser.close()

