import urllib.request
from bs4 import BeautifulSoup
import sys

sys.stdout.reconfigure(encoding='utf-8')
headers = {'User-Agent': 'Mozilla/5.0'}

def analyze_vertical(url, name):
    req = urllib.request.Request(url, headers=headers)
    html = urllib.request.urlopen(req).read().decode('utf-8')
    soup = BeautifulSoup(html, 'html.parser')
    
    print(f"==================================================")
    print(f"DETALLE VERTICAL: {name} ({url})")
    print(f"==================================================")
    
    # Buscar botones data-config-group
    org_buttons = soup.find_all(attrs={'data-config-group': True})
    print(f"Cantidad de modelos/opciones con 'Ver módulos': {len(org_buttons)}")
    for btn in org_buttons:
        btn_title = btn.find(class_='nexa-config-org-title') or btn.find(['h3', 'h4', 'strong'])
        title_txt = btn_title.get_text(strip=True) if btn_title else btn.get_text(strip=True)
        gid = btn.get('data-config-group')
        print(f"  - [Grupo {gid}] {title_txt}")
        
    # Buscar las pantallas de detalle (data-config-detail o similar)
    details = soup.find_all(attrs={'data-config-detail': True}) or soup.find_all(class_='nexa-config-detail')
    print(f"\nPantallas de detalle encontradas: {len(details)}")
    for d in details:
        h = d.find(['h2', 'h3', 'h4'])
        h_txt = h.get_text(strip=True) if h else 'Sin título'
        gid = d.get('data-config-detail') or d.get('data-group-id')
        print(f"  - [Detalle {gid}] {h_txt}")

analyze_vertical('https://nexa.com.ar/salud/', 'SALUD')
analyze_vertical('https://nexa.com.ar/empresas/', 'EMPRESAS')
analyze_vertical('https://nexa.com.ar/finanzas/', 'FINANCIERAS')
analyze_vertical('https://nexa.com.ar/mutuales/', 'MUTUALES')
