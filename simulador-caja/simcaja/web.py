"""Local web interface. Standard library only, bound to this machine."""
import json
from copy import deepcopy
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path

from .analisis import informe
from .excel import a_bytes
from .parametros import (E27_CON, E27_SIN, MIS_DATOS, cargar_datos, cargar_legales, guardar_datos, normalizar)

PAGINA = Path(__file__).parent / "static" / "index.html"
XLSX = "application/vnd.openxmlformats-officedocument.spreadsheetml.sheet"
HOSTS = {"127.0.0.1", "localhost"}


def _legales(uvt_2027):
    legales = cargar_legales()
    if uvt_2027:
        if not 0 < uvt_2027 < 1_000_000:
            raise ValueError("UVT de 2027 inválida")
        legales = deepcopy(legales)
        for k in (E27_SIN, E27_CON):
            legales["escenarios"][k]["uvt"] = uvt_2027
    return legales


class Manejador(BaseHTTPRequestHandler):
    def _responder(self, codigo, cuerpo, tipo="application/json; charset=utf-8", extra=()):
        if not isinstance(cuerpo, bytes):
            cuerpo = json.dumps(cuerpo, ensure_ascii=False).encode()
        self.send_response(codigo)
        for k, v in (("Content-Type", tipo), ("Content-Length", str(len(cuerpo))), ("Cache-Control", "no-store"),
                     ("X-Content-Type-Options", "nosniff"), *extra):
            self.send_header(k, v)
        self.end_headers()
        self.wfile.write(cuerpo)

    def _local(self):
        """Reject other hosts and origins, so no website can read the data through the browser."""
        host = self.headers.get("Host", "")
        origen = self.headers.get("Origin")
        if host.rsplit(":", 1)[0] in HOSTS and origen in (None, f"http://{host}"):
            return True
        self._responder(403, {"error": "Solo se admite acceso local"})
        return False

    def do_GET(self):
        if not self._local():
            return
        if self.path == "/":
            self._responder(200, PAGINA.read_bytes(), "text/html; charset=utf-8")
        elif self.path == "/api/datos":
            datos, ruta = cargar_datos()
            self._responder(200, {"datos": datos, "archivo": ruta.name,
                                  "uvt_2027": cargar_legales()["escenarios"][E27_SIN]["uvt"]})
        else:
            self._responder(404, {"error": "No existe"})

    def do_POST(self):
        if not self._local():
            return
        if self.headers.get_content_type() != "application/json":
            return self._responder(415, {"error": "Se espera JSON"})
        try:
            cuerpo = json.loads(self.rfile.read(int(self.headers.get("Content-Length", 0))))
            datos = normalizar(cuerpo["datos"])
            if self.path == "/api/guardar":
                guardar_datos(datos)
                return self._responder(200, {"archivo": MIS_DATOS.name})
            legales = _legales(cuerpo.get("uvt_2027"))
            inf = informe(datos, legales)
            if self.path == "/api/simular":
                self._responder(200, inf)
            elif self.path == "/api/excel":
                self._responder(200, a_bytes(inf, datos, legales), XLSX,
                                [("Content-Disposition", 'attachment; filename="impacto_en_caja.xlsx"')])
            else:
                self._responder(404, {"error": "No existe"})
        except (ValueError, KeyError, TypeError, AttributeError) as e:
            self._responder(400, {"error": f"Revise los datos: {e}"})

    def log_message(self, *a):
        pass


def servir(puerto=8765):
    with ThreadingHTTPServer(("127.0.0.1", puerto), Manejador) as s:
        print(f"Simulador en http://127.0.0.1:{s.server_address[1]} (Ctrl+C para salir)")
        try:
            s.serve_forever()
        except KeyboardInterrupt:
            pass
