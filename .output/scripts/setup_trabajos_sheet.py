import gspread
from google.oauth2.credentials import Credentials

creds = Credentials.from_authorized_user_file(r'.output\Tokens\google_token.json')
gc = gspread.authorize(creds)
sh = gc.open_by_key('1UQ8aNZJp4_MCc_XDWztUzQNWVk_Hy-KLehBXaaHfT58')
trabajos_id = 0

# Colors for states
# Finalizado: #b7e1cd -> red: 0.718, green: 0.882, blue: 0.804
# En curso: #fce8b2 -> red: 0.988, green: 0.910, blue: 0.698
# Pendiente: #f4c7c3 -> red: 0.957, green: 0.780, blue: 0.765
# Pausado / Cancelado: #e0e0e0 -> red: 0.878, green: 0.878, blue: 0.878

rules = [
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
        'index': 0
    },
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
        'index': 1
    },
    {
        'rule': {
            'ranges': [{'sheetId': trabajos_id, 'startRowIndex': 1, 'startColumnIndex': 0, 'endColumnIndex': 6}],
            'booleanRule': {
                'condition': {
                    'type': 'CUSTOM_FORMULA',
                    'values': [{'userEnteredValue': '=$D2="Pendiente"'}]
                },
                'format': {
                    'backgroundColor': {'red': 0.957, 'green': 0.780, 'blue': 0.765}
                }
            }
        },
        'index': 2
    },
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
        'index': 3
    },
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
        'index': 4
    }
]

requests = []

# Conditional formatting rules
for r in rules:
    requests.append({'addConditionalFormatRule': r})

# Data validations
# Col A: Clientes -> Referencias!A2:A
requests.append({
    'setDataValidation': {
        'range': {
            'sheetId': trabajos_id,
            'startRowIndex': 1,
            'startColumnIndex': 0,
            'endColumnIndex': 1
        },
        'rule': {
            'condition': {
                'type': 'ONE_OF_RANGE',
                'values': [{'userEnteredValue': '=Referencias!$A$2:$A'}]
            },
            'showCustomUi': True,
            'strict': True
        }
    }
})

# Col B: Dev -> Referencias!B2:B
requests.append({
    'setDataValidation': {
        'range': {
            'sheetId': trabajos_id,
            'startRowIndex': 1,
            'startColumnIndex': 1,
            'endColumnIndex': 2
        },
        'rule': {
            'condition': {
                'type': 'ONE_OF_RANGE',
                'values': [{'userEnteredValue': '=Referencias!$B$2:$B'}]
            },
            'showCustomUi': True,
            'strict': True
        }
    }
})

# Col D: Estado -> Pendiente, En curso, Finalizado, Pausado, Cancelado
requests.append({
    'setDataValidation': {
        'range': {
            'sheetId': trabajos_id,
            'startRowIndex': 1,
            'startColumnIndex': 3,
            'endColumnIndex': 4
        },
        'rule': {
            'condition': {
                'type': 'ONE_OF_LIST',
                'values': [
                    {'userEnteredValue': 'Pendiente'},
                    {'userEnteredValue': 'En curso'},
                    {'userEnteredValue': 'Finalizado'},
                    {'userEnteredValue': 'Pausado'},
                    {'userEnteredValue': 'Cancelado'}
                ]
            },
            'showCustomUi': True,
            'strict': True
        }
    }
})

body = {'requests': requests}
res = sh.batch_update(body)
print('Batch update successful!')
