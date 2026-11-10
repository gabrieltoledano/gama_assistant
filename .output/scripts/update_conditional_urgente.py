import gspread
from google.oauth2.credentials import Credentials

creds = Credentials.from_authorized_user_file(r'.output\Tokens\google_token.json')
gc = gspread.authorize(creds)
sh = gc.open_by_key('1UQ8aNZJp4_MCc_XDWztUzQNWVk_Hy-KLehBXaaHfT58')
trabajos_id = 0

# Clear existing rules
meta = sh.fetch_sheet_metadata()
cfs = []
for s in meta.get('sheets', []):
    if s.get('properties', {}).get('sheetId') == 0:
        cfs = s.get('conditionalFormats', [])

if cfs:
    reqs = [{'deleteConditionalFormatRule': {'sheetId': 0, 'index': 0}} for _ in cfs]
    sh.batch_update({'requests': reqs})
    print(f'Cleared {len(cfs)} old rules.')

# Colors:
# Rojo suave (Urgente o Pendiente <= 5 dias): #f4c7c3 -> red: 0.957, green: 0.780, blue: 0.765
# Celeste / Azul suave (Pendiente por defecto): #cfe2f3 -> red: 0.812, green: 0.886, blue: 0.953
# Finalizado: #b7e1cd -> red: 0.718, green: 0.882, blue: 0.804
# En curso: #fce8b2 -> red: 0.988, green: 0.910, blue: 0.698
# Pausado: #e0e0e0 -> red: 0.878, green: 0.878, blue: 0.878
# Cancelado: #e0e0e0 -> red: 0.878, green: 0.878, blue: 0.878

rules = [
    # 0. Prioridad Urgente (siempre rojo prioritario)
    {
        'rule': {
            'ranges': [{'sheetId': 0, 'startRowIndex': 1, 'startColumnIndex': 0, 'endColumnIndex': 7}],
            'booleanRule': {
                'condition': {
                    'type': 'CUSTOM_FORMULA',
                    'values': [{'userEnteredValue': '=$E2="Urgente"'}]
                },
                'format': {
                    'backgroundColor': {'red': 0.957, 'green': 0.780, 'blue': 0.765}
                }
            }
        },
        'index': 0
    },
    # 1. Activo (Pendiente o En curso) con deadline proximo (<= 5 dias de hoy)
    {
        'rule': {
            'ranges': [{'sheetId': 0, 'startRowIndex': 1, 'startColumnIndex': 0, 'endColumnIndex': 7}],
            'booleanRule': {
                'condition': {
                    'type': 'CUSTOM_FORMULA',
                    'values': [{'userEnteredValue': '=(($D2="Pendiente")+($D2="En curso"))*($F2<=(TODAY()+5))*($F2>0)'}]
                },
                'format': {
                    'backgroundColor': {'red': 0.957, 'green': 0.780, 'blue': 0.765}
                }
            }
        },
        'index': 1
    },
    # 2. Pendiente por defecto (celeste / azul suave)
    {
        'rule': {
            'ranges': [{'sheetId': 0, 'startRowIndex': 1, 'startColumnIndex': 0, 'endColumnIndex': 7}],
            'booleanRule': {
                'condition': {
                    'type': 'CUSTOM_FORMULA',
                    'values': [{'userEnteredValue': '=$D2="Pendiente"'}]
                },
                'format': {
                    'backgroundColor': {'red': 0.812, 'green': 0.886, 'blue': 0.953}
                }
            }
        },
        'index': 2
    },
    # 3. Finalizado
    {
        'rule': {
            'ranges': [{'sheetId': 0, 'startRowIndex': 1, 'startColumnIndex': 0, 'endColumnIndex': 7}],
            'booleanRule': {
                'condition': {
                    'type': 'CUSTOM_FORMULA',
                    'values': [{'userEnteredValue': '=$D2="Finalizado"'}]
                },
                'format': {
                    'backgroundColor': {'red': 0.718, 'green': 0.882, 'blue': 0.804}
                }
            }
        },
        'index': 3
    },
    # 4. En curso
    {
        'rule': {
            'ranges': [{'sheetId': 0, 'startRowIndex': 1, 'startColumnIndex': 0, 'endColumnIndex': 7}],
            'booleanRule': {
                'condition': {
                    'type': 'CUSTOM_FORMULA',
                    'values': [{'userEnteredValue': '=$D2="En curso"'}]
                },
                'format': {
                    'backgroundColor': {'red': 0.988, 'green': 0.910, 'blue': 0.698}
                }
            }
        },
        'index': 4
    },
    # 5. Pausado
    {
        'rule': {
            'ranges': [{'sheetId': 0, 'startRowIndex': 1, 'startColumnIndex': 0, 'endColumnIndex': 7}],
            'booleanRule': {
                'condition': {
                    'type': 'CUSTOM_FORMULA',
                    'values': [{'userEnteredValue': '=$D2="Pausado"'}]
                },
                'format': {
                    'backgroundColor': {'red': 0.878, 'green': 0.878, 'blue': 0.878}
                }
            }
        },
        'index': 5
    },
    # 6. Cancelado
    {
        'rule': {
            'ranges': [{'sheetId': 0, 'startRowIndex': 1, 'startColumnIndex': 0, 'endColumnIndex': 7}],
            'booleanRule': {
                'condition': {
                    'type': 'CUSTOM_FORMULA',
                    'values': [{'userEnteredValue': '=$D2="Cancelado"'}]
                },
                'format': {
                    'backgroundColor': {'red': 0.878, 'green': 0.878, 'blue': 0.878}
                }
            }
        },
        'index': 6
    }
]

reqs_add = [{'addConditionalFormatRule': r} for r in rules]
sh.batch_update({'requests': reqs_add})
print('New conditional formatting rules with Urgente -> Red applied successfully!')

