import gspread
from google.oauth2.credentials import Credentials

creds = Credentials.from_authorized_user_file(r'.output\Tokens\google_token.json')
gc = gspread.authorize(creds)
sh = gc.open_by_key('1UQ8aNZJp4_MCc_XDWztUzQNWVk_Hy-KLehBXaaHfT58')

formulas_to_test = [
    '=($D2="Pendiente")*($E2<=(TODAY()+5))*($E2>0)',
    '=($D2="Pendiente")*ISNUMBER($E2)*($E2<=(TODAY()+5))',
    '=Y($D2="Pendiente"; $E2<>""; $E2<=(HOY()+5))',
    '=AND($D2="Pendiente", $E2<=(TODAY()+5))'
]

for f in formulas_to_test:
    req = {
        'requests': [{
            'addConditionalFormatRule': {
                'rule': {
                    'ranges': [{'sheetId': 0, 'startRowIndex': 1, 'startColumnIndex': 0, 'endColumnIndex': 6}],
                    'booleanRule': {
                        'condition': {'type': 'CUSTOM_FORMULA', 'values': [{'userEnteredValue': f}]},
                        'format': {'backgroundColor': {'red': 0.9, 'green': 0.7, 'blue': 0.7}}
                    }
                },
                'index': 0
            }
        }]
    }
    try:
        sh.batch_update(req)
        print('SUCCESS with formula:', f)
        sh.batch_update({'requests': [{'deleteConditionalFormatRule': {'sheetId': 0, 'index': 0}}]})
        break
    except Exception as e:
        print('Failed for formula:', f, '| Error:', str(e)[:120])

