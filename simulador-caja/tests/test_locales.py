"""Tests B and C use real income, so inputs and expected values live outside git."""
from copy import deepcopy

import pytest
import yaml

from simcaja.motor import impacto, simular
from simcaja.parametros import ESCENARIOS, MIS_DATOS, cargar_datos

RUTA = MIS_DATOS.parent / "pruebas_locales.yaml"
pytestmark = pytest.mark.skipif(not (RUTA.exists() and MIS_DATOS.exists()), reason="sin datos locales")


@pytest.fixture
def casos():
    return yaml.safe_load(RUTA.read_text(encoding="utf-8"))


@pytest.fixture
def datos():
    # Reference assumptions of the tests, so later edits to mis_datos.yaml do not break them.
    ruta = MIS_DATOS.parent / "pruebas_datos.yaml"
    return cargar_datos(ruta if ruta.exists() else MIS_DATOS)[0]


def test_b_anio_completo(casos, datos, legales):
    r = simular(datos, legales)
    for k in ESCENARIOS:
        for campo, v in casos["B"]["esperado"][k].items():
            assert r[k]["resumen"][campo] == pytest.approx(v, abs=casos["B"]["tolerancia"]), (k, campo)


@pytest.mark.parametrize("tipo", ["no_salarial", "no_cotiza", "salarial"])
def test_b_rango_del_impacto(casos, datos, legales, tipo):
    d = deepcopy(datos)
    for p in d["pagos"]:
        if p["tipo"] != "prima_legal":
            p["tipo"] = tipo
    assert impacto(simular(d, legales)) == pytest.approx(casos["B"]["impacto"][tipo], abs=casos["B"]["tolerancia"])


def test_c_procedimiento_2(casos, datos, legales):
    r = simular(datos, legales)
    for k in ESCENARIOS:
        e = casos["C"]["esperado"][k]
        assert r[k]["porcentajes"] == pytest.approx((e["s1"], e["s2"]), abs=0.0001), k
        for campo in ("retenciones", "saldo_declaracion"):
            assert r[k]["resumen"][campo] == pytest.approx(e[campo], abs=casos["C"]["tolerancia"]), (k, campo)
