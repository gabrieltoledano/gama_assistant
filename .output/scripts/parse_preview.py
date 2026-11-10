import re
import gspread
from google.oauth2.credentials import Credentials

creds = Credentials.from_authorized_user_file(r'.output\Tokens\google_token.json')
gc = gspread.authorize(creds)
sh = gc.open_by_key('1UQ8aNZJp4_MCc_XDWztUzQNWVk_Hy-KLehBXaaHfT58')
ws_ref = sh.worksheet('Referencias')
clientes_ref = set(ws_ref.col_values(1)[1:])

with open(r'.output\Scripts\doc_trabajos_raw.txt', encoding='utf-8') as f:
    text = f.read()

# Let's inspect line by line to map exact entries
lines = text.splitlines()

# We need to extract:
# Dev: Maxi or Gabi
# Section/Estado: En curso -> En curso, Stand by -> Pausado, Finalizados -> Finalizado, Para empezar -> Pendiente, etc.
# Cliente, Titulo, Estado, Deadline, Descripcion, Nota
print('Loaded lines:', len(lines))

