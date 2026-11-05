import urllib.request
import re
from bs4 import BeautifulSoup
import json
import sys

sys.stdout.reconfigure(encoding='utf-8')

base_url = 'https://nexa.com.ar'

headers = {'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64)'}

def get_soup(url):
    req = urllib.request.Request(url, headers=headers)
    html = urllib.request.urlopen(req).read().decode('utf-8')
    return BeautifulSoup(html, 'html.parser'), html

soup, html = get_soup(base_url)

# 1. Menu links
nav_links = []
for a in soup.find_all('a', href=True):
    href = a['href']
    text = a.get_text(strip=True)
    if 'nexa.com.ar' in href or href.startswith('/'):
        nav_links.append({'text': text, 'href': href})

print("=== ENLACES DETECTADOS EN LA HOME ===")
seen = set()
for l in nav_links:
    key = (l['text'], l['href'])
    if key not in seen and l['text']:
        seen.add(key)
        print(f"- {l['text']} -> {l['href']}")

# 2. Check all unique internal pages
pages_to_check = set()
for l in nav_links:
    href = l['href']
    if href.startswith('/'):
        href = base_url + href
    if href.startswith(base_url) and not href.endswith(('.png', '.jpg', '.pdf', '.css', '.js')) and '#' not in href:
        pages_to_check.add(href)

print("\n=== PÁGINAS ÚNICAS A ANALIZAR ===")
for p in sorted(pages_to_check):
    print(f"Página: {p}")

# 3. Analyze each page
for p in sorted(pages_to_check):
    print(f"\n" + "="*50)
    print(f"ANALIZANDO PÁGINA: {p}")
    try:
        p_soup, p_html = get_soup(p)
        title = p_soup.title.string if p_soup.title else ''
        print(f"Título: {title}")
        
        # Buscar botones o links "Ver módulos" o similares
        mod_links = []
        for a in p_soup.find_all(['a', 'button', 'div', 'span']):
            txt = a.get_text(strip=True)
            if 'módulo' in txt.lower() or 'modulo' in txt.lower() or 'ver modulos' in txt.lower() or 'ver módulos' in txt.lower():
                mod_links.append({'tag': a.name, 'text': txt, 'attrs': a.attrs})
        
        print(f"Coincidencias con 'módulos': {len(mod_links)}")
        for m in mod_links[:10]:
            print(f"  [{m['tag']}] {m['text']} -> attrs: {m['attrs']}")
            
        # Buscar secciones con modales o divs ocultos o id de módulos
        mod_sections = p_soup.find_all(attrs={'class': re.compile(r'modulo|modal|popup|tab|drawer', re.I)})
        print(f"Secciones/Contenedores de módulos/modales: {len(mod_sections)}")
        for ms in mod_sections[:10]:
            cl = ms.get('class', [])
            mid = ms.get('id', '')
            h_tags = [h.get_text(strip=True) for h in ms.find_all(['h2', 'h3', 'h4', 'h5'])]
            print(f"  ID: {mid}, Class: {cl}, Headings: {h_tags[:5]}")
            
    except Exception as e:
        print(f"Error analizando {p}: {e}")
