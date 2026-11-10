"""
parse_doc.py - Parser estructurado para extraer trabajos del documento de Google Docs
"""
import re
import json

with open(r'.output\Scripts\doc_trabajos_raw.txt', encoding='utf-8') as f:
    lines = f.readlines()

# Map aliases to exact names in Referencias
CLIENT_MAP = {
    'COLLINS': 'Collins',
    'GOARPUBLICIDAD': 'Goar Publicidad',
    'DESTIN': 'Destin',
    'ARD': 'ARD',
    'HENKO': 'Henko',
    'TERAPIA OCUPACIONAL': 'Terapia Ocupacional',
    'ALPROS': 'Alpros',
    'AMORAMARILLO': 'Amor Amarillo',
    'MULTIPERCHAS': 'Multiperchas',
    'DHERMAESTETICA': 'Dhermaestetica',
    'ELGIRODE180': 'Elgirode180',
    'ZANELLATO': 'Zanellato',
    'SUMMITAGRO AR': 'SummitAgro AR',
    'SHIMANO': 'Shimano',
    'BAIC': 'Baic', # or check if Baic is in Ref
    'RACE MATE': 'RaceMate',
    'IEA': 'IEA Ingeniería',
    'MAQUIPHENOL': 'From Patagonia', # Maquiphenol is From Patagonia or client
    'RAPA': 'Rapa',
    'DPK': 'DPK',
    'CHERY Y LINK&CO': 'Luxcar', # or Luxcar
    'HOGAR OBRERO': 'Hogar Obrero',
    'AUTING': 'Auting',
    'PM70': 'Pm70',
    'FAEN': 'Faen',
    'GRANOTEC': 'Granotec',
    'DHERMA': 'Dhermaestetica',
    'OFFICETRACK': 'Entertek Solutions',
    'ORI-TEC': 'Ori-tec',
    'CEM': 'CEM Argentina',
    'ELECTROSHOP': 'Electroshop',
    'KARAOKE': 'Karaoke producciones',
    'OSPICAL': 'Ospical',
    'MAZFREN': 'Mazfren',
    'LAUTING': 'Auting',
    'TRANSMEJ': 'Transmej',
    'COCCHIOLA': 'Cocchiola',
    'IQC': 'IQC',
    'CORDON ANDINO': 'Cordon Andino',
    'NEXA': 'Nexa',
    'MICROPLAST': 'Microplast',
    'LIBRERIA BAHIA': 'Libreria Bahia',
    'ASCENSION': 'Coop. Ascensión',
    'GLOBAL HUMANITARIA': 'Global Humanitaria',
    'ATE': 'ATE Capital',
    'VENTRY': 'Ventry',
    'ROIGACADEMY': 'Roig Academy',
    'META SOLUTIONS': 'Meta Solutions',
    'OFFGRID': 'Offgrid',
    'DERMOESTETICA': 'Dhermaestetica',
    'AERATION': 'Aeration',
    'PUROEQUILIBRIO': 'Puro Equilibrio',
    'BORSON': 'Borson',
    'TWIST': 'Twist Online',
    'EASYLIVING': 'Easyliving',
    'TANDIL MARATON': 'Tandil Maraton',
    'KM0': 'KM0'
}

print('Parser script ready.')

