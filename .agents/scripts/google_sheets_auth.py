import os
import json
import sys
from http.server import HTTPServer, BaseHTTPRequestHandler
from urllib.parse import urlparse, parse_qs
import requests

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CLIENT_SECRET_FILE = os.path.join(BASE_DIR, 'docs', 'client_secret_1074799421235-cav0ekefrhsejgf655ft5u0ebu2e019q.apps.googleusercontent.com.json')
TOKENS_DIR = os.path.join(BASE_DIR, 'tokens')
TOKEN_PATH = os.path.join(TOKENS_DIR, 'google_token.json')

class OAuthCallbackHandler(BaseHTTPRequestHandler):
    def log_message(self, format, *args):
        return # Silenciar logs de consola de HTTP

    def do_GET(self):
        query_components = parse_qs(urlparse(self.path).query)
        if 'code' in query_components:
            code = query_components['code'][0]
            
            # Cargar credenciales del cliente
            with open(CLIENT_SECRET_FILE, 'r', encoding='utf-8') as f:
                secret_data = json.load(f)

            client_info = secret_data.get('installed') or secret_data.get('web')
            client_id = client_info['client_id']
            client_secret = client_info['client_secret']

            # Intercambiar codigo por token
            token_url = "https://oauth2.googleapis.com/token"
            payload = {
                'code': code,
                'client_id': client_id,
                'client_secret': client_secret,
                'redirect_uri': 'http://localhost:8080/',
                'grant_type': 'authorization_code'
            }

            res = requests.post(token_url, data=payload)
            token_res = res.json()

            if 'access_token' in token_res:
                os.makedirs(TOKENS_DIR, exist_ok=True)
                token_data = {
                    "token": token_res.get("access_token"),
                    "refresh_token": token_res.get("refresh_token"),
                    "token_uri": token_url,
                    "client_id": client_id,
                    "client_secret": client_secret,
                    "scopes": ["https://www.googleapis.com/auth/spreadsheets", "https://www.googleapis.com/auth/drive"]
                }
                with open(TOKEN_PATH, 'w', encoding='utf-8') as tf:
                    json.dump(token_data, tf, indent=2)

                self.send_response(200)
                self.send_header('Content-type', 'text/html; charset=utf-8')
                self.end_headers()
                self.wfile.write("<h1>¡Autorizacion Exitosa!</h1><p>El token ha sido guardado correctamente. Ya podes cerrar esta ventana.</p>".encode('utf-8'))
                print("\n✅ TOKEN_GUARDADO_EXITOSAMENTE")
                sys.exit(0)
            else:
                self.send_response(400)
                self.end_headers()
                self.wfile.write(f"Error obteniendo token: {token_res}".encode('utf-8'))
        else:
            self.send_response(400)
            self.end_headers()
            self.wfile.write(b"No se recibio parametro code.")

def run_listener():
    server_address = ('localhost', 8080)
    httpd = HTTPServer(server_address, OAuthCallbackHandler)
    print("Servidor OAuth2 escuchando en http://localhost:8080/ ...")
    httpd.serve_forever()

if __name__ == '__main__':
    run_listener()
