import http.server
import socketserver
import webbrowser
import os
import threading

PORT = 8000
DIRECTORY = os.path.dirname(os.path.abspath(__file__))

class Handler(http.server.SimpleHTTPRequestHandler):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, directory=DIRECTORY, **kwargs)

def start_server():
    with socketserver.TCPServer(("", PORT), Handler) as httpd:
        print(f"Servidor rodando em http://localhost:{PORT}")
        print("Pressione Ctrl+C para encerrar.")
        httpd.serve_forever()

if __name__ == "__main__":
    # Start server in a background thread if using script directly
    server_thread = threading.Thread(target=start_server, daemon=True)
    server_thread.start()
    
    # Open browser automatically pointing to the webapp index
    url = f"http://localhost:{PORT}/webapp/index.html"
    print(f"Abrindo navegador em: {url}")
    webbrowser.open(url)
    
    try:
        # Keep main thread alive
        server_thread.join()
    except KeyboardInterrupt:
        print("\nServidor finalizado pelo usuário.")
