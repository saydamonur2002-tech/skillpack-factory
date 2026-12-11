"""F9: yalnız testte kullanılan sahte (stub) API servisi.

127.0.0.1 üzerinde rastgele bir portta çalışır; gerçek bir üçüncü taraf servisin davranışını taklit eder:
Bearer (ya da EVDS biçiminde `key` başlığı) anahtar ve kapsam denetimi, CSV ucu, programlanabilir yanıtlar (429 + Retry-After, 5xx, yavaş
yanıt, yönlendirme, büyük veya bozuk gövde). Anahtarların yalnız SHA-256 özetini tutar. İnternete
açılmaz; adres sabit olarak geri döngüdür.
"""

import hashlib
import http.server
import threading
import time


class SahteServis:
    def __init__(self, anahtarlar, csv_bytes):
        # anahtarlar: {anahtar: {kapsam, ...}} — yalnız özetleri saklanır
        self._keys = {hashlib.sha256(k.encode()).hexdigest(): set(v) for k, v in anahtarlar.items()}
        self.csv = csv_bytes
        self.program = []        # sıradaki isteklere uygulanacak eylemler
        self.istekler = []       # (yol, yetki_gecerli_mi, kapsamlar)
        self.kabuller = []       # her isteğin Accept başlığı
        self.lock = threading.Lock()
        servis = self

        class Handler(http.server.BaseHTTPRequestHandler):
            protocol_version = "HTTP/1.1"

            def log_message(self, *args):
                pass

            def _send(self, code, body=b"", headers=None):
                self.send_response(code)
                for k, v in (headers or {}).items():
                    self.send_header(k, v)
                if "Content-Length" not in (headers or {}) and "Transfer-Encoding" not in (headers or {}):
                    self.send_header("Content-Length", str(len(body)))
                self.send_header("Connection", "close")
                self.end_headers()
                if body:
                    try:
                        self.wfile.write(body)
                    except OSError:
                        pass

            def do_GET(self):
                auth = self.headers.get("Authorization", "")
                scopes = None
                if self.path.startswith("/evds/"):  # EVDS biçimi: önek yok, anahtar yalnız `key` başlığında
                    key = self.headers.get("key", "")
                    scopes = servis._keys.get(hashlib.sha256(key.encode()).hexdigest()) if key else None
                elif auth.startswith("Bearer "):
                    scopes = servis._keys.get(hashlib.sha256(auth[7:].encode()).hexdigest())
                with servis.lock:
                    servis.istekler.append((self.path, scopes is not None, sorted(scopes or ())))
                    servis.kabuller.append(self.headers.get("Accept"))
                    action = servis.program.pop(0) if servis.program else None
                if action:
                    kind = action[0]
                    if kind == "durum":
                        return self._send(action[1], action[3] if len(action) > 3 else b"", action[2])
                    if kind == "uyku":
                        time.sleep(action[1])
                    if kind == "buyuk":
                        return self._send(200, b"a" * action[1])
                    if kind == "parcali":  # Content-Length yok, chunked büyük gövde
                        self.send_response(200)
                        self.send_header("Transfer-Encoding", "chunked")
                        self.send_header("Connection", "close")
                        self.end_headers()
                        try:
                            for _ in range(action[1] // 4096 + 1):
                                self.wfile.write(b"1000\r\n" + b"b" * 4096 + b"\r\n")
                            self.wfile.write(b"0\r\n\r\n")
                        except OSError:
                            pass
                        return None
                    if kind == "bozuk":
                        return self._send(200, b"\xff\xfe\x00bozuk")
                if scopes is None:
                    return self._send(401, b'{"hata":"anahtar"}', {"Content-Type": "application/json"})
                if self.path == "/v1/satis.csv":
                    if "satis:oku" not in scopes:
                        return self._send(403, b'{"hata":"kapsam"}', {"Content-Type": "application/json"})
                    return self._send(200, servis.csv, {"Content-Type": "text/csv; charset=utf-8"})
                if self.path.startswith("/evds/series="):  # parametreler yolun içinde, '?' yok
                    params = dict(kv.split("=", 1) for kv in self.path[len("/evds/"):].split("&"))
                    body = ('{"totalCount":1,"items":[{"Tarih":"%s","%s":"50.97760000"}]}'
                            % (params.get("startDate"), params.get("series", "").replace(".", "_"))).encode()
                    return self._send(200, body, {"Content-Type": "application/json"})
                if self.path == "/v1/yanki":  # anahtarı gövdede geri yansıtan kötü servis
                    return self._send(200, ("yanki " + auth).encode())
                return self._send(404, b'{"hata":"yok"}', {"Content-Type": "application/json"})

            def do_POST(self):
                with servis.lock:
                    servis.istekler.append((self.path, False, ["POST"]))
                self._send(405)

        self.httpd = http.server.ThreadingHTTPServer(("127.0.0.1", 0), Handler)
        self.httpd.daemon_threads = True
        self.port = self.httpd.server_address[1]
        self.thread = threading.Thread(target=self.httpd.serve_forever, daemon=True)

    def __enter__(self):
        self.thread.start()
        return self

    def __exit__(self, *exc):
        self.httpd.shutdown()
        self.httpd.server_close()

    def sayi(self):
        with self.lock:
            return len(self.istekler)
