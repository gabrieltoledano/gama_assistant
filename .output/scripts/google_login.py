import os, json, sys, requests
from http.server import HTTPServer, BaseHTTPRequestHandler
from urllib.parse import urlparse, parse_qs, quote

if sys.stdout.encoding != 'utf-8':
    try:
        sys.stdout.reconfigure(encoding='utf-8')
    except Exception:
        pass

try:
    from .config import TOKEN_PATH, CLIENT_SECRET_FILE, TOKENS_DIR
except (ImportError, ValueError):
    from config import TOKEN_PATH, CLIENT_SECRET_FILE, TOKENS_DIR

SCOPES = [
    'https://www.googleapis.com/auth/presentations',
    'https://www.googleapis.com/auth/spreadsheets',
    'https://www.googleapis.com/auth/documents',
    'https://www.googleapis.com/auth/forms',
    'https://www.googleapis.com/auth/drive',
    'https://www.googleapis.com/auth/webmasters',
    'https://www.googleapis.com/auth/webmasters.readonly',
    'https://www.googleapis.com/auth/gmail.modify'
]

if not os.path.exists(CLIENT_SECRET_FILE):
    raise FileNotFoundError(f"No se encontró archivo de credenciales en {CLIENT_SECRET_FILE}. Por favor guardá tu client_secret.json en {TOKENS_DIR}.")

with open(CLIENT_SECRET_FILE, 'r', encoding='utf-8') as f:
    secret_data = json.load(f)

client_info = secret_data.get('installed') or secret_data.get('web')
CLIENT_ID = client_info['client_id']
CLIENT_SECRET = client_info['client_secret']
REDIRECT_URI = 'http://localhost:8085/'

class OAuthCallbackHandler(BaseHTTPRequestHandler):
    def log_message(self, format, *args):
        return

    def do_GET(self):
        query_components = parse_qs(urlparse(self.path).query)
        if 'code' in query_components:
            code = query_components['code'][0]
            
            token_url = "https://oauth2.googleapis.com/token"
            data = {
                'code': code,
                'client_id': CLIENT_ID,
                'client_secret': CLIENT_SECRET,
                'redirect_uri': REDIRECT_URI,
                'grant_type': 'authorization_code'
            }
            
            resp = requests.post(token_url, data=data)
            if resp.status_code == 200:
                token_json = resp.json()
                
                os.makedirs(TOKENS_DIR, exist_ok=True)
                
                save_data = {
                    'token': token_json.get('access_token'),
                    'refresh_token': token_json.get('refresh_token'),
                    'token_uri': 'https://oauth2.googleapis.com/token',
                    'client_id': CLIENT_ID,
                    'client_secret': CLIENT_SECRET,
                    'scopes': SCOPES
                }
                
                with open(TOKEN_PATH, 'w', encoding='utf-8') as f:
                    json.dump(save_data, f, indent=2)
                
                self.send_response(200)
                self.send_header('Content-type', 'text/html; charset=utf-8')
                self.end_headers()
                success_html = """
                <html>
                <body style="font-family: Arial, sans-serif; display: flex; align-items: center; justify-content: center; height: 100vh; margin: 0; background-color: #f4f6f8;">
                    <div style="background: white; padding: 40px; border-radius: 12px; box-shadow: 0 4px 12px rgba(0,0,0,0.1); text-align: center; max-width: 400px;">
                        <h2 style="color: #2e7d32; margin-top: 0;">¡Conectado con éxito!</h2>
                        <p style="color: #555; line-height: 1.5;">El token de acceso se ha guardado en tu proyecto. Ya podés cerrar esta pestaña y volver a la terminal.</p>
                    </div>
                </body>
                </html>
                """
                self.wfile.write(success_html.encode('utf-8'))
                print("\n✅ TOKEN_GUARDADO_EXITOSAMENTE")
                
                # Cerrar el servidor después de responder
                import threading
                threading.Thread(target=self.server.shutdown).start()
            else:
                self.send_response(500)
                self.send_header('Content-type', 'text/html; charset=utf-8')
                self.end_headers()
                self.wfile.write(f"Error al canjear el código: {resp.text}".encode('utf-8'))
                print(f"\n❌ Error al canjear token: {resp.text}")

def main():
    scope_str = " ".join(SCOPES)
    auth_url = (
        f"https://accounts.google.com/o/oauth2/auth?"
        f"response_type=code&"
        f"client_id={CLIENT_ID}&"
        f"redirect_uri={quote(REDIRECT_URI)}&"
        f"scope={quote(scope_str)}&"
        f"access_type=offline&"
        f"prompt=consent"
    )

    print("\n" + "="*70)
    print("🔐 INICIANDO AUTENTICACIÓN GOOGLE WORKSPACE")
    print("="*70)
    print("\nSe abrirá automáticamente tu navegador para que inicies sesión y aceptes los permisos.")
    print("Si no se abre, copiá y pegá este enlace en tu navegador:")
    print(f"\nAUTH_URL_START\n{auth_url}\nAUTH_URL_END\n")

    try:
        import webbrowser
        webbrowser.open(auth_url)
    except Exception:
        pass

    server_address = ('', 8085)
    httpd = HTTPServer(server_address, OAuthCallbackHandler)
    print("⏳ Esperando respuesta de Google en http://localhost:8085/ ...")
    try:
        httpd.serve_forever()
    except KeyboardInterrupt:
        print("\nCancelado por el usuario.")

if __name__ == '__main__':
    main()
