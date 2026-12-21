"""Test A: monthly withholding increase, published by El Tiempo (procedure 1, salary only)."""
import pytest

from simcaja.motor import simular
from simcaja.parametros import E27_CON, E27_SIN, normalizar


@pytest.mark.parametrize("salario, aumento", [
    (6_000_000, 45_000), (7_000_000, 107_000), (8_000_000, 149_000),
    (10_000_000, 145_000), (15_000_000, 241_000), (25_000_000, 235_000)])
def test_aumento_mensual(legales, salario, aumento):
    d = normalizar({"salario_2026": salario, "procedimiento": 1, "modo_tope_exenta": "mensual"})
    r = simular(d, legales)
    ret = [r[k]["meses"][0]["retencion"] for k in (E27_CON, E27_SIN)]
    assert ret[0] - ret[1] == pytest.approx(aumento, abs=1000)
