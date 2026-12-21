"""Rules checked against hand calculations with fictitious amounts."""
import subprocess
from datetime import date
from io import BytesIO

import openpyxl
import pytest

from simcaja.analisis import ahorro_voluntario, desglose, fecha_declaracion, informe
from simcaja.excel import a_bytes
from simcaja.motor import aportes_mes, impacto, impuesto_tabla, simular, tarifa_ibc
from simcaja.parametros import E26, E27_CON, E27_SIN, ESCENARIOS, RAIZ, normalizar


def datos(salario=12_000_000, anual=None, **otros):
    d = {"salario_2026": salario, **otros}
    if anual:
        d["anios"] = {"2026": dict(anual), "2027": dict(anual)}
    return normalizar(d)


def decl(d, legales, k):
    return simular(d, legales)[k]["declaracion"]


@pytest.mark.parametrize("uvt, esperado", [
    (65, 0), (95, 2.7), (150, 3 + 55 * .19), (640, 72 + 280 * .33),
    (700, 164 + 60 * .35), (1000, 271 + 55 * .37), (2400, 772 + 100 * .39)])
def test_tabla_383_del_texto_conciliado(legales, uvt, esperado):
    assert impuesto_tabla(legales["escenarios"][E27_CON]["tabla_retencion"], uvt) == pytest.approx(esperado)


@pytest.mark.parametrize("smlmv, tarifa", [
    (1, .04), (3, .04), (3.01, .045), (4, .045), (4.01, .055), (10, .055), (10.01, .06), (20, .06), (20.01, .065), (25, .065)])
def test_salud_con_reforma(legales, smlmv, tarifa):
    assert tarifa_ibc(legales["escenarios"][E27_CON]["salud"], smlmv) == tarifa


@pytest.mark.parametrize("smlmv, hoy, pensional", [
    (3.99, 0, 0), (4, .01, .015), (7, .01, .018), (10.99, .01, .018), (11, .01, .025), (16, .012, .025),
    (17, .012, .025), (17.5, .014, .025), (20, .018, .028), (20.1, .02, .03)])
def test_solidaridad(legales, smlmv, hoy, pensional):
    assert tarifa_ibc(legales["escenarios"][E26]["solidaridad"], smlmv) == hoy
    assert tarifa_ibc(legales["reforma_pensional"]["solidaridad"], smlmv) == pensional


def test_ibc_regla_del_40_y_tope(legales):
    ley = legales["escenarios"][E26]
    pagos = {"salario": 10e6, "salarial": 0, "no_salarial": 10e6, "no_cotiza": 5e6, "prima_legal": 5e6}
    assert aportes_mes(pagos, ley, ley["solidaridad"])["ibc"] == 12e6
    assert aportes_mes({**pagos, "salario": 90e6}, ley, ley["solidaridad"])["ibc"] == 25 * ley["salario_minimo"]


def test_procedimiento_1_liquida_la_prima_aparte(legales):
    prima = [{"concepto": "Prima", "mes": 6, "valor": 8_000_000, "tipo": "prima_legal"}]
    d = datos(procedimiento=1, modo_tope_exenta="mensual", pagos=prima)
    m = simular(d, legales)[E26]["meses"]
    u = 52374
    exenta = min(2_000_000, 790 * u / 12 - m[0]["exenta"])
    esperado = impuesto_tabla(legales["escenarios"][E26]["tabla_retencion"], (8_000_000 - exenta) / u) * u
    assert m[5]["retencion"] - m[4]["retencion"] == pytest.approx(esperado) and esperado > 0


def test_porcentaje_fijo_y_retencion_observada(legales):
    d = datos(anual={"porcentaje_fijo": {"s1": .10, "s2": .12}, "retenciones": {2: 999_999}})
    m = simular(d, legales)[E26]["meses"]
    assert m[0]["retencion"] == pytest.approx(m[0]["base_retencion"] * .10)
    assert m[1]["retencion"] == 999_999
    assert m[7]["retencion"] == pytest.approx(m[7]["base_retencion"] * .12)


def test_tope_conjunto_limita_y_lo_de_afuera_suma(legales):
    libre, lleno = decl(datos(), legales, E27_CON), decl(datos(anual={"afc_mes": 3_000_000}), legales, E27_CON)
    assert lleno["beneficios_usados"] == pytest.approx(min(.4 * (144e6 - lleno["aportes"]), 1180 * 55673))
    assert lleno["espacio_tope"] == 0 and lleno["impuesto"] < libre["impuesto"]
    extra = decl(datos(anual={"afc_mes": 3_000_000, "dependientes_adicionales": 6,
                              "compras_factura_electronica": 5_000_000_000}), legales, E27_CON)
    assert lleno["base_gravable"] - extra["base_gravable"] == pytest.approx((4 * 40 + 240) * 55673)


def test_deducciones_mensuales_tienen_tope(legales):
    a = {"dependiente_387": True, "medicina_prepagada_mes": 5e6, "intereses_vivienda_mes": 9e6}
    m = simular(datos(20e6, anual=a), legales)[E26]["meses"][0]
    assert m["deducciones"] == pytest.approx((32 + 16 + 100) * 52374)
    assert m["resta"] <= .4 * m["neto_aportes"] + 1


def test_4x1000_solo_se_deduce_sin_reforma(legales):
    d = datos(anual={"gmf_pagado": 1_000_000})
    assert decl(d, legales, E27_SIN)["deducciones"] == 500_000
    assert decl(d, legales, E27_CON)["deducciones"] == 0


def test_dividendos(legales):
    d = datos(20e6, anual={"dividendos": 100e6})
    u, base = 55673, decl(d, legales, E27_SIN)["base_gravable"]
    tabla = legales["escenarios"][E27_SIN]["tabla_renta"]
    esperado = (impuesto_tabla(tabla, (base + 100e6) / u) - impuesto_tabla(tabla, base / u) - (100e6 / u - 1090) * .19) * u
    assert decl(d, legales, E27_SIN)["impuesto_dividendos"] == pytest.approx(esperado)
    assert decl(d, legales, E27_CON)["impuesto_dividendos"] == pytest.approx((100e6 - 300 * u) * .10)


def test_cesantias_gravadas_en_parte(legales):
    # 20,000,000 / 52,374 = 381.9 UVT: 90% exempt.
    r = simular(datos(20e6, anual={"cesantias_consignadas": 20e6}), legales)[E26]
    assert r["declaracion"]["cesantias_exentas"] == pytest.approx(20e6 * 1.12 * .9)
    assert r["resumen"]["ingresos"] == pytest.approx(240e6 + 2.4e6)  # only the interest is cash


def test_arriendo_resta_costos_y_suma_caja(legales):
    r0, r1 = (simular(datos(anual=a), legales)[E26] for a in (None, {"arriendo_mes": 2e6, "costos_arriendo_mes": 5e5}))
    assert r1["declaracion"]["base_gravable"] - r0["declaracion"]["base_gravable"] == pytest.approx(18e6)
    assert r1["resumen"]["ingresos"] - r0["resumen"]["ingresos"] == pytest.approx(18e6)


def test_promulgacion_en_2027_aplaza_la_renta_no_la_salud(legales, ejemplo):
    ejemplo["promulgada_en_2026"] = False
    r = simular(ejemplo, legales)
    con = legales["escenarios"][E27_CON]
    assert r[E27_CON]["declaracion"]["exenta_25"] > 630 * con["uvt"]
    assert r[E27_CON]["resumen"]["salud"] > r[E27_SIN]["resumen"]["salud"]
    assert r[E27_CON]["resumen"]["impuesto"] <= r[E27_SIN]["resumen"]["impuesto"]
    assert con["exenta_25"]["tope_uvt"] == 630  # parameters are not mutated


def test_reforma_pensional_es_independiente(legales, ejemplo):
    antes = simular(ejemplo, legales)
    ejemplo["reforma_pensional"] = True
    despues = simular(ejemplo, legales)
    for k in (E27_SIN, E27_CON):
        a, b = antes[k]["meses"], despues[k]["meses"]
        assert a[2]["solidaridad"] == b[2]["solidaridad"] and a[3]["solidaridad"] < b[3]["solidaridad"]


def test_identidades_de_caja(legales, ejemplo):
    r = simular(ejemplo, legales)
    for k in ESCENARIOS:
        x = r[k]["resumen"]
        assert x["caja_gravable"] == pytest.approx(
            x["caja_calendario"] + x["saldo_anterior_pagado"] - x["saldo_declaracion"]
            + x["anticipo_siguiente"] - x["anticipo_descontado"])
    assert sum(p["efecto"] for p in desglose(ejemplo, legales)) == pytest.approx(impacto(r))


def test_ahorro_afc_no_supera_el_espacio(legales, ejemplo):
    r = simular(ejemplo, legales)
    for k, a in ahorro_voluntario(ejemplo, legales, r).items():
        assert 0 < a["ahorro"] < a["aporte"], k


@pytest.mark.parametrize("nit, fecha", [
    ("01", date(2027, 8, 10)), ("08", date(2027, 8, 13)), ("09", date(2027, 8, 17)), ("26", date(2027, 8, 27)),
    ("27", date(2027, 9, 1)), ("62", date(2027, 9, 24)), ("65", date(2027, 9, 28)), ("67", date(2027, 10, 1)),
    ("89", date(2027, 10, 19)), ("99", date(2027, 10, 26)), ("00", date(2027, 10, 26))])
def test_fechas_publicadas_de_declaracion(legales, nit, fecha):
    assert fecha_declaracion(nit, 2027, legales) == fecha


def test_excel_tiene_todo_el_detalle(legales, ejemplo):
    inf = informe(ejemplo, legales)
    wb = openpyxl.load_workbook(BytesIO(a_bytes(inf, ejemplo, legales)))
    assert [h for h in wb.sheetnames if h.startswith("Mes ")] == ["Mes " + inf["escenarios"][k]["escenario"] for k in ESCENARIOS]
    assert wb["Resumen"]["D8"].value == inf["escenarios"][E27_CON]["resumen"]["caja_gravable"]


def test_datos_invalidos():
    for malo in ({"salario_2026": 0}, {"salario_2026": 1, "salari": 2}, {"salario_2026": 1, "procedimiento": 3}):
        with pytest.raises(ValueError):
            normalizar(malo)


def test_datos_personales_fuera_de_git():
    r = subprocess.run(["git", "check-ignore", "datos/mis_datos.yaml", "salidas/x.xlsx", "datos/otro.yaml"],
                       cwd=RAIZ, capture_output=True, text=True)
    if r.returncode == 128:
        pytest.skip("no es un repositorio git")
    assert len(r.stdout.split()) == 3
