import json
import threading
from http.client import HTTPConnection
from http.server import ThreadingHTTPServer

import pytest
import yaml

from simcaja.parametros import EJEMPLO
from simcaja.web import Manejador


@pytest.fixture
def pedir():
    s = ThreadingHTTPServer(("127.0.0.1", 0), Manejador)
    threading.Thread(target=s.serve_forever, daemon=True).start()

    def f(ruta, cuerpo=None, **cab):
        c = HTTPConnection("127.0.0.1", s.server_address[1])
        c.request("POST" if cuerpo else "GET", ruta, json.dumps(cuerpo) if cuerpo else None,
                  {"Content-Type": "application/json", **cab})
        r = c.getresponse()
        return r.status, r.read()
    yield f
    s.shutdown()
    s.server_close()


def test_simular_y_exportar(pedir):
    datos = yaml.safe_load(EJEMPLO.read_text(encoding="utf-8"))
    codigo, cuerpo = pedir("/api/simular", {"datos": datos})
    assert codigo == 200 and json.loads(cuerpo)["impacto_gravable"] < 0
    codigo, cuerpo = pedir("/api/excel", {"datos": datos, "uvt_2027": 55000})
    assert codigo == 200 and cuerpo[:2] == b"PK"


def test_rechaza_datos_malos_y_otros_origenes(pedir):
    assert pedir("/api/simular", {"datos": {"salario_2026": 0}})[0] == 400
    assert pedir("/api/datos", Host="sitio.example")[0] == 403
    assert pedir("/api/datos", Origin="https://sitio.example")[0] == 403
