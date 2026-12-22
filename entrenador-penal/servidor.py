"""Estrado: entrenador personal de derecho penal y litigación oral. Servidor local (solo esta computadora)."""
import io, json, os, re, sys, threading, traceback, webbrowser
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from urllib.parse import parse_qs, unquote, urlparse
from motor import ia, nucleo as nu, transcriptor as tr

PUERTO = int(os.environ.get("ENTRENADOR_PUERTO", 8710))
WEB = nu.RAIZ / "web"
TIPOS = {".html": "text/html; charset=utf-8", ".css": "text/css; charset=utf-8", ".js": "text/javascript; charset=utf-8", ".svg": "image/svg+xml",
         ".webm": "video/webm", ".mp4": "video/mp4", ".m4a": "audio/mp4", ".mp3": "audio/mpeg", ".wav": "audio/wav", ".ogg": "audio/ogg", ".opus": "audio/ogg", ".aac": "audio/aac"}
AUDIO = {".webm", ".mp4", ".m4a", ".mp3", ".wav", ".ogg", ".opus", ".aac"}
SID = r"([a-z0-9-]{3,40})"


class M(BaseHTTPRequestHandler):
    protocol_version = "HTTP/1.1"

    def log_message(self, *a): pass

    # --- respuestas ---
    def enviar(self, cuerpo, tipo="application/json; charset=utf-8", codigo=200, cab=None):
        if not isinstance(cuerpo, bytes): cuerpo = json.dumps(cuerpo, ensure_ascii=False).encode()
        self.send_response(codigo)
        for k, v in {"Content-Type": tipo, "Content-Length": len(cuerpo), "Cache-Control": "no-store", "X-Content-Type-Options": "nosniff", "X-Frame-Options": "DENY",
                     "Content-Security-Policy": "default-src 'self'; img-src 'self' data:; media-src 'self' blob:; style-src 'self' 'unsafe-inline'; frame-ancestors 'none'; base-uri 'none'; form-action 'none'", **(cab or {})}.items():
            self.send_header(k, str(v))
        self.end_headers(); self.wfile.write(cuerpo)

    def archivo(self, p):
        """Con soporte de Range para poder adelantar los videos."""
        if not p.is_file(): return self.enviar(dict(error="No encontré el archivo."), codigo=404)
        n = p.stat().st_size; a, b, cod = 0, n - 1, 200
        m = re.match(r"bytes=(\d*)-(\d*)$", self.headers.get("Range", ""))
        if m and n and (m[1] or m[2]):
            a, b = (int(m[1]), min(int(m[2] or n - 1), n - 1)) if m[1] else (max(0, n - int(m[2])), n - 1)
            if a > b: return self.enviar(b"", codigo=416, cab={"Content-Range": f"bytes */{n}"})
            cod = 206
        self.send_response(cod)
        for k, v in {"Content-Type": TIPOS.get(p.suffix.lower(), "application/octet-stream"), "Content-Length": b - a + 1, "Accept-Ranges": "bytes", "Cache-Control": "no-store", "X-Content-Type-Options": "nosniff"}.items(): self.send_header(k, str(v))
        if cod == 206: self.send_header("Content-Range", f"bytes {a}-{b}/{n}")
        self.end_headers()
        with p.open("rb") as f:
            f.seek(a); q = b - a + 1
            while q > 0 and (x := f.read(min(q, 1 << 18))): self.wfile.write(x); q -= len(x)

    # --- pedidos ---
    def permitido(self):
        ok = {f"127.0.0.1:{PUERTO}", f"localhost:{PUERTO}"}
        o = self.headers.get("Origin")
        return self.headers.get("Host") in ok and (o is None or o in {"http://" + h for h in ok}) and self.headers.get("Sec-Fetch-Site", "same-origin") in ("same-origin", "none")

    def largo(self, tope):
        try: n = int(self.headers.get("Content-Length") or 0)
        except ValueError: n = -1
        if n < 0 or n > tope:
            self.close_connection = True
            raise nu.Aviso("El archivo es demasiado grande.")
        return n

    def json(self):
        try:
            d = json.loads(self.rfile.read(self.largo(2_000_000)) or b"{}")
            assert isinstance(d, dict); return d
        except (ValueError, AssertionError): raise nu.Aviso("El pedido llegó mal formado.")

    def atender(self, metodo):
        if not self.permitido():
            self.close_connection = True
            return self.enviar(dict(error="Pedido rechazado."), codigo=403)
        u = urlparse(self.path); self.ruta = unquote(u.path); self.q = {k: v[0] for k, v in parse_qs(u.query).items()}
        try:
            for met, patron, f in RUTAS:
                if met == metodo and (m := re.fullmatch(patron, self.ruta)):
                    r = f(self, *m.groups())
                    return self.enviar(r) if r is not None else None
            if metodo == "GET" and not self.ruta.startswith("/api/"):
                p = (WEB / (self.ruta.lstrip("/") or "index.html")).resolve()
                if p.is_relative_to(WEB) and p.is_file(): return self.enviar(p.read_bytes(), TIPOS.get(p.suffix, "application/octet-stream"))
            self.close_connection = True
            self.enviar(dict(error="No existe esa página."), codigo=404)
        except (nu.Aviso, ia.ErrorIA, RuntimeError) as e:
            self.close_connection = True  # puede quedar cuerpo sin leer
            self.enviar(dict(error=str(e)), codigo=400)
        except (BrokenPipeError, ConnectionResetError, ConnectionAbortedError): pass
        except Exception:
            traceback.print_exc(); self.close_connection = True; self.enviar(dict(error="Ocurrió un error interno. Mirá la ventana negra de la app para ver el detalle."), codigo=500)

    def do_GET(self): self.atender("GET")
    def do_POST(self): self.atender("POST")
    def do_DELETE(self): self.atender("DELETE")


def estado(h):
    c = nu.config(); return dict(ia=ia.estado(c), voz=tr.estado(c), config=nu.config_publica())


def poner_config(h):
    r = nu.guardar_config(h.json()); tr.precargar(nu.config()); return r


def transcribir(h):
    """Cuerpo: audio. Con ?sesion y ?etapa además queda guardado como tramo."""
    datos = h.rfile.read(h.largo(400_000_000))
    try: ini = max(0.0, float(h.q.get("inicio", 0)))
    except ValueError: ini = 0.0
    final = h.q.get("vista") != "1"  # vista=1: adelanto rápido que se muestra mientras se habla y no se guarda
    r = tr.transcribir(io.BytesIO(datos), nu.config(), ini, final, nu.nombres_del_caso(h.q["sesion"]) if h.q.get("sesion") else "")
    if final and h.q.get("sesion") and h.q.get("etapa") in ("oral", "replica", "audiencia"): nu.agregar_tramo(h.q["sesion"], h.q["etapa"], r, ini)
    return r


def _ext(h):
    e = os.path.splitext(h.q.get("nombre", ""))[1].lower()
    if e not in AUDIO: raise nu.Aviso("Formato no admitido. Usá mp3, m4a, wav, ogg, webm o mp4.")
    return e


def grabar(h, sid):
    n = h.largo(3_000_000_000); e = _ext(h); nu.sesion(sid)
    d = nu.MIS / "grabaciones" / sid; d.mkdir(parents=True, exist_ok=True)
    et = h.q.get("etapa", "oral"); et = et if et in ("oral", "replica", "audiencia") else "oral"
    i = 1
    while (p := d / f"{et}-{i}{e}").exists(): i += 1
    with p.open("wb") as f:
        while n > 0:
            x = h.rfile.read(min(n, 1 << 20))
            if not x: break
            f.write(x); n -= len(x)
    if n:
        p.unlink(); raise nu.Aviso("La grabación llegó incompleta.")
    with nu.candado:
        s = nu.sesion(sid); s["grabaciones"].append(dict(archivo=p.name, etapa=et, video=h.q.get("video") == "1", fecha=nu.ahora())); nu.guardar(s)
    return dict(archivo=p.name)


def ver_grabacion(h, sid, nombre):
    if not re.fullmatch(r"[a-z]+-\d+\.[a-z0-9]+", nombre): raise nu.Aviso("Nombre inválido.")
    h.archivo(nu.MIS / "grabaciones" / nu._id(sid) / nombre)


def material(h):
    nombre = h.q.get("nombre", "material"); b = h.rfile.read(h.largo(60_000_000))
    if nombre.lower().endswith(".pdf"):
        try: from pypdf import PdfReader
        except ImportError: raise nu.Aviso("Falta el lector de PDF. Ejecutá INSTALAR.bat.")
        try: t = "\n".join(p.extract_text() or "" for p in PdfReader(io.BytesIO(b)).pages)
        except Exception: raise nu.Aviso("No pude leer ese PDF. Puede estar protegido o dañado.")
    elif nombre.lower().endswith((".txt", ".md")):
        try: t = b.decode("utf-8-sig")
        except UnicodeDecodeError: t = b.decode("cp1252", "replace")
    else: raise nu.Aviso("Solo se pueden cargar archivos PDF o TXT.")
    return dict(id=nu.agregar_material(os.path.splitext(os.path.basename(nombre))[0], t))


def con_json(f): return lambda h, *a: f(h.json(), *a)
def ok(f): return lambda h, *a: (f(*a), dict(ok=True))[1]


def avanzar(d, sid): return nu.vista(nu.avanzar(sid, d.get("etapa"), d))


def reevaluar(h, sid):
    s = nu.sesion(sid)
    if s["etapa"] != "devolucion": raise nu.Aviso("Todavía no terminaste la práctica.")
    if (s.get("evaluacion") or {}).get("estado") != "trabajando" or h.q.get("forzar"): nu.evaluar_en_segundo_plano(sid)
    return nu.vista(nu.sesion(sid))


RUTAS = [
    ("GET", "/api/estado", estado), ("GET", "/api/inicio", lambda h: nu.inicio()), ("POST", "/api/config", poner_config),
    ("GET", "/api/practica", lambda h: dict(oratoria=nu.PRACTICA["oratoria"], audiencias=[{k: a[k] for k in ("id", "titulo", "roles", "hechos")} | dict(pieza=nu.PRACTICA["piezas"][a["pieza"]]["nombre"]) for a in nu.PRACTICA["audiencias"]],
                                              temas=nu.PRACTICA["temas"], piezas={k: v["nombre"] for k, v in nu.PRACTICA["piezas"].items() if k not in ("habla", "interrogatorio", "contraexamen")}, propios=nu.casos_propios())),
    ("POST", "/api/sesion", con_json(lambda d: nu.vista(nu.iniciar(d.get("tipo"), d.get("ref"), d.get("rol"))))),
    ("GET", f"/api/sesion/{SID}", lambda h, s: nu.vista(nu.sesion(s))), ("DELETE", f"/api/sesion/{SID}", ok(nu.borrar_sesion)),
    ("POST", f"/api/sesion/{SID}/avanzar", con_json(avanzar)), ("POST", f"/api/sesion/{SID}/evaluar", reevaluar),
    ("POST", f"/api/sesion/{SID}/autoevaluar", con_json(lambda d, s: nu.vista(nu.autoevaluar(s, d.get("estados") or [], d.get("errores"))))),
    ("POST", f"/api/sesion/{SID}/contraparte", lambda h, s: nu.vista(nu.replica_ia(s))),
    ("POST", f"/api/sesion/{SID}/turno", con_json(lambda d, s: nu.vista(nu.turno(s, d.get("texto", ""), d.get("segundos"))))),
    ("POST", f"/api/sesion/{SID}/reiniciar-voz", con_json(lambda d, s: (nu.borrar_tramos(s, d.get("etapa")), dict(ok=True))[1])),
    ("POST", f"/api/sesion/{SID}/grabacion", grabar), ("GET", f"/api/sesion/{SID}/grabacion/([^/]+)", ver_grabacion),
    ("POST", "/api/transcribir", transcribir), ("GET", "/api/historial", lambda h: nu.historial()),
    ("POST", "/api/caso", con_json(lambda d: dict(id=nu.generar_caso(d.get("tema"), str(d.get("relato") or ""), d.get("rol"), d.get("pieza"), str(d.get("articulos") or ""))["id"]))),
    ("GET", "/api/biblioteca", lambda h: dict(resultados=nu.buscar(h.q["q"], 25) if h.q.get("q", "").strip() else [], fallos=[nu.fuente("f:" + k) for k in nu.FALLOS], materiales=nu.materiales(),
                                               normas=[dict(nombre=n["nombre"], url=n["url"], arts=len(n["arts"]), parcial=n["parcial"], origen=n["origen"]) for n in nu.CORPUS["normas"].values()])),
    ("POST", "/api/material", material), ("DELETE", f"/api/material/{SID}", ok(nu.borrar_material)),
    ("POST", "/api/profe", con_json(lambda d: nu.preguntar_profe(d.get("pregunta", "")))),
]


class Servidor(ThreadingHTTPServer):
    daemon_threads = True
    allow_reuse_address = os.name != "nt"  # en Windows permitiría dos copias en el mismo puerto

    def handle_error(self, request, client_address):  # el navegador cortó la conexión: no es un error de la app
        if not isinstance(sys.exc_info()[1], ConnectionError): super().handle_error(request, client_address)


def main():
    url = f"http://127.0.0.1:{PUERTO}/"
    abrir = "--sin-navegador" not in sys.argv
    try: s = Servidor(("127.0.0.1", PUERTO), M)
    except OSError:
        print("La app ya estaba abierta (o el puerto está ocupado). Abro el navegador en", url)
        if abrir: webbrowser.open(url)
        return
    # si la app se cerró en medio de una evaluación, se retoma sola
    for x in nu.todas():
        if x["etapa"] == "devolucion" and not x.get("terminada"): nu.evaluar_en_segundo_plano(x["id"])
    tr.precargar(nu.config())
    print(f"\n  Estrado está funcionando en {url}\n  Dejá esta ventana abierta mientras practicás. Para salir, cerrala.\n")
    if abrir: threading.Timer(.6, webbrowser.open, [url]).start()
    try: s.serve_forever()
    except KeyboardInterrupt: pass


if __name__ == "__main__":
    main()
