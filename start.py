from http.server import ThreadingHTTPServer, SimpleHTTPRequestHandler
from pathlib import Path
from functools import partial
import webbrowser, threading
root=Path(__file__).resolve().parent
url='http://localhost:8767/'
try:
    server=ThreadingHTTPServer(('127.0.0.1',8767),partial(SimpleHTTPRequestHandler,directory=str(root)))
except OSError as e:
    print('Не удалось запустить сервер:',e)
    raise SystemExit(1)
print('MathTest:',url,'\nДля остановки нажмите Ctrl+C. После установки приложение доступно офлайн.')
threading.Timer(.4,lambda:webbrowser.open(url)).start()
try: server.serve_forever()
except KeyboardInterrupt: pass
finally: server.server_close()
