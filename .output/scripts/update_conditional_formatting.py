import gspread
from google.oauth2.credentials import Credentials

creds = Credentials.from_authorized_user_file(r'.output\Tokens\google_token.json')
gc = gspread.authorize(creds)
sh = gc.open_by_key('1UQ8aNZJp4_MCc_XDWztUzQNWVk_Hy-KLehBXaaHfT58')
trabajos_id = 0

# Colors
# Rojo suave (Pendiente urgente <= 5 dias): #f4c7c3 -> red: 0.957, green: 0.780, blue: 0.765
# Celeste / Azul suave (Pendiente por defecto): #cfe2f3 -> red: 0.812, green: 0.886, blue: 0.953
# Finalizado: #b7e1cd -> red: 0.718, green: 0.882, blue: 0.804
# En curso: #fce8b2 -> red: 0.988, green: 0.910, blue: 0.698
# Pausado / Cancelado: #e0e0e0 -> red: 0.878, green: 0.878, blue: 0.878

rules = [
    # 0. Pendiente con deadline proximo (<= 5 dias de hoy, y celda E con fecha valida)
    {
        'rule': {
            'ranges': [{'sheetId': trabajos_id, 'startRowIndex': 1, 'startColumnIndex': 0, 'endColumnIndex': 6}],
            'booleanRule': {
                'condition': {
                    'type': 'CUSTOM_FORMULA',
                    'values': [{'userEnteredValue': '=($D2="Pendiente")*($E2<=(TODAY()+5))*($E2>0)'}]
                },
                'format': {
                    'backgroundColor': {'red': 0.957, 'green': 0.780, 'blue': 0.765}
                }
            }
        },
        'index': 0
    },
    # 1. Pendiente por defecto (celeste / azul suave)
    {
        'rule': {
            'ranges': [{'sheetId': trabajos_id, 'startRowIndex': 1, 'startColumnIndex': 0, 'endColumnIndex': 6}],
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
        'index': 1
    },
    # 2. Finalizado
    {
        'rule': {
            'ranges': [{'sheetId': trabajos_id, 'startRowIndex': 1, 'startColumnIndex': 0, 'endColumnIndex': 6}],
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
        'index': 2
    },
    # 3. En curso
    {
        'rule': {
            'ranges': [{'sheetId': trabajos_id, 'startRowIndex': 1, 'startColumnIndex': 0, 'endColumnIndex': 6}],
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
        'index': 3
    },
    # 4. Pausado
    {
        'rule': {
            'ranges': [{'sheetId': trabajos_id, 'startRowIndex': 1, 'startColumnIndex': 0, 'endColumnIndex': 6}],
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
        'index': 4
    },
    # 5. Cancelado
    {
        'rule': {
            'ranges': [{'sheetId': trabajos_id, 'startRowIndex': 1, 'startColumnIndex': 0, 'endColumnIndex': 6}],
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
        'index': 5
    }
]

requests = [{'addConditionalFormatRule': r} for r in rules]
body = {'requests': requests}
res = sh.batch_update(body)
print('New conditional formatting rules applied successfully!')
