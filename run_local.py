from http.server import ThreadingHTTPServer, SimpleHTTPRequestHandler
from pathlib import Path
import os
import socket
import webbrowser

ROOT = Path(__file__).resolve().parent
os.chdir(ROOT)

server = None
for port in range(8765, 8796):
    try:
        server = ThreadingHTTPServer(("127.0.0.1", port), SimpleHTTPRequestHandler)
        break
    except OSError:
        continue

if server is None:
    raise SystemExit("Не удалось найти свободный порт в диапазоне 8765–8795.")

url = f"http://127.0.0.1:{server.server_port}/index.html"
print("\nЛаборатория анализов крови запущена.")
print(f"Адрес: {url}")
print("Для остановки нажмите Ctrl+C в этом окне. Сервер доступен только на этом компьютере.\n")
webbrowser.open(url)

try:
    server.serve_forever()
except KeyboardInterrupt:
    print("\nСервер остановлен.")
finally:
    server.server_close()
