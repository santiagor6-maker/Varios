"""Analyses on top of the engine: breakdown, sensitivity, savings, calendar and alerts."""
from copy import deepcopy
from datetime import date, timedelta

from .motor import declaracion, impacto, legales_efectivos, simular, tarifa_ibc
from .parametros import E26, E27_CON, E27_SIN, ESCENARIOS

MESES = ["enero", "febrero", "marzo", "abril", "mayo", "junio", "julio", "agosto",
         "septiembre", "octubre", "noviembre", "diciembre"]

# Order matters: each step is measured with the previous ones already applied.
PASOS = [
    ("Salud", ["salud"]),
    ("Tabla del impuesto de renta", ["tabla_renta", "tabla_retencion"]),
    ("Tope de la renta exenta del 25%", ["exenta_25"]),
    ("Tope conjunto", ["tope_conjunto"]),
    ("Dependientes", ["dependiente_adicional"]),
    ("Dividendos", ["dividendos"]),
    ("Deducción del 4x1000", ["gmf_deducible"]),
]


def desglose(d, legales):
    """Split the reform's impact on taxable-year cash into its causes."""
    esc = legales["escenarios"]
    mezcla = deepcopy(legales)
    actual = mezcla["escenarios"][E27_CON] = deepcopy(esc[E27_SIN])
    caja = lambda leg: simular(d, leg)[E27_CON]["resumen"]["caja_gravable"]
    previo, filas, usadas = caja(mezcla), [], set()
    for nombre, claves in PASOS:
        usadas.update(claves)
        actual.update({k: esc[E27_CON][k] for k in claves})
        nuevo = caja(mezcla)
        filas.append({"causa": nombre, "efecto": nuevo - previo})
        previo = nuevo
    resto = caja(legales) - previo
    if abs(resto) > 0.5:
        filas.append({"causa": "Otros cambios", "efecto": resto})
    return filas


def sensibilidad(d, legales):
    def corrida(cambio=None, leg=legales):
        x = deepcopy(d)
        if cambio:
            cambio(x)
        r = simular(x, leg)
        return {"caja_sin": r[E27_SIN]["resumen"]["caja_gravable"],
                "caja_con": r[E27_CON]["resumen"]["caja_gravable"], "impacto": impacto(r)}

    aumentos = sorted({0.0, 0.02, 0.04, 0.06, 0.08, 0.10, 0.12, round(d["aumento_2027"], 4)})
    filas = {"Aumento salarial": [
        {"caso": f"{v:.1%}".replace(".", ","), "actual": abs(v - d["aumento_2027"]) < 1e-6,
         **corrida(lambda x, v=v: x.update(aumento_2027=v))} for v in aumentos]}

    bonos = [i for i, p in enumerate(d["pagos"]) if "bono" in p["concepto"].lower() and "salarios" in p]
    if bonos:
        i, actual = bonos[0], d["pagos"][bonos[0]]["salarios"]
        filas["Tamaño del bono (en salarios)"] = [
            {"caso": f"{v:g}".replace(".", ","), "actual": v == actual,
             **corrida(lambda x, v=v: x["pagos"][i].update(salarios=v))}
            for v in sorted({0, 1, 2, 3, 4, actual})]

    def tipo(x, t):
        for p in x["pagos"]:
            if p["tipo"] != "prima_legal":
                p["tipo"] = t
    tipos = {p["tipo"] for p in d["pagos"]} - {"prima_legal"}
    filas["Tratamiento de bono y extralegales"] = [
        {"caso": n, "actual": tipos == {t}, **corrida(lambda x, t=t: tipo(x, t))}
        for t, n in (("no_cotiza", "No cotizan"), ("no_salarial", "No salariales, regla del 40%"),
                     ("salarial", "Salariales"))]

    uvt = legales["escenarios"][E27_SIN]["uvt"]
    casos = []
    for v in (uvt - 600, uvt - 300, uvt, uvt + 300, uvt + 600):
        leg = deepcopy(legales)
        for k in (E27_SIN, E27_CON):
            leg["escenarios"][k]["uvt"] = v
        casos.append({"caso": f"{v:,}".replace(",", "."), "actual": v == uvt, **corrida(leg=leg)})
    filas["UVT definitiva de 2027"] = casos

    filas["Fecha de promulgación de la ley"] = [
        {"caso": n, "actual": d["promulgada_en_2026"] is v,
         **corrida(lambda x, v=v: x.update(promulgada_en_2026=v))}
        for v, n in ((True, "En 2026"), (False, "En 2027: renta cambia desde 2028"))]

    filas["Reforma pensional (Ley 2381)"] = [
        {"caso": n, "actual": d["reforma_pensional"] is v,
         **corrida(lambda x, v=v: x.update(reforma_pensional=v))} for v, n in ((False, "No aplica"), (True, "Desde abril de 2027"))]
    return filas


def ahorro_voluntario(d, legales, res):
    """Tax saved by using all remaining room with AFC / voluntary pension."""
    salida = {}
    for k in ESCENARIOS:
        legal, dec = legales["escenarios"][k], res[k]["declaracion"]
        vol = legal["afc_pension_voluntaria"]
        # The 25% exemption shrinks as AFC grows when its cap does not bind, so test the optimum numerically.
        propio = min(vol["tarifa"] * (dec["ingresos_laborales"] + dec["arriendos_y_otros"]),
                     vol["tope_uvt"] * legal["uvt"]) - dec["afc"]
        tope = max(0.0, min(propio, dec["espacio_tope"] / (1 - legal["exenta_25"]["tarifa"])))
        aporte, menor = 0.0, dec["impuesto"]
        for i in range(1, 201):
            x = tope * i / 200
            imp = declaracion(res[k]["meses"], d, legal, x)["impuesto"]
            if imp < menor:
                aporte, menor = x, imp
        salida[k] = {"aporte": aporte, "ahorro": dec["impuesto"] - menor,
                     "ahorro_por_peso": (dec["impuesto"] - menor) / aporte if aporte else 0.0}
    return salida


def festivos(anio, reglas):
    dias = set()
    for mes, dia, traslada in reglas:
        f = date(anio, mes, dia)
        dias.add(f + timedelta(days=-f.weekday() % 7) if traslada else f)
    return dias


def fecha_declaracion(nit, anio, legales):
    """Due date of the personal return for the last two NIT digits."""
    grupo = ((int(nit) or 100) - 1) // 2
    libres = festivos(anio, legales["festivos"])
    for tramo in legales["plazos_renta"]:
        if grupo < tramo["grupos"]:
            faltan, f = tramo["primer_dia_habil"] + grupo, date(anio, tramo["mes"], 1)
            while True:
                if f.weekday() < 5 and f not in libres:
                    faltan -= 1
                    if not faltan:
                        return f
                f += timedelta(days=1)
        grupo -= tramo["grupos"]


def calendario(d, legales, res):
    """2027 month by month, plus the 2027 return paid in 2028."""
    nit = d["nit_dos_digitos"]
    fechas = {a: fecha_declaracion(nit, a, legales) if nit else None for a in (2027, 2028)}
    salida = {}
    for k in (E27_SIN, E27_CON):
        saldo26 = res[E26]["resumen"]["saldo_declaracion"]
        mes_pago = fechas[2027].month if fechas[2027] else 10
        filas, acum = [], 0.0
        for f in res[k]["meses"]:
            pago = saldo26 if f["mes"] == mes_pago else 0.0
            acum += f["caja"] - pago
            filas.append({"mes": f["mes"], "caja": f["caja"], "declaracion": pago,
                          "disponible": f["caja"] - pago, "acumulado": acum})
        salida[k] = {"meses": filas, "saldo_2026": saldo26,
                     "saldo_2027": res[k]["resumen"]["saldo_declaracion"]}
    return {"escenarios": salida,
            "fecha_2027": fechas[2027].isoformat() if fechas[2027] else None,
            "fecha_2028": fechas[2028].isoformat() if fechas[2028] else None}


def alertas(d, legales, res):
    pesos = lambda x: "$" + f"{x:,.0f}".replace(",", ".")
    num = lambda x, n=2: f"{x:.{n}f}".replace(".", ",")
    salida = []
    esc = legales["escenarios"]
    con = res[E27_CON]
    escalones = [t[0] for t in esc[E27_CON]["salud"] if t[0] > 0]
    smlmv, tabla = esc[E27_CON]["salario_minimo"], esc[E27_CON]["salud"]
    base = con["meses"][11]["pagos"]["salario"]
    for e in escalones:
        if e * smlmv < base <= e * smlmv * 1.10:
            antes, ahora = tarifa_ibc(tabla, e), tarifa_ibc(tabla, base / smlmv)
            salida.append(f"Con reforma, el salario de 2027 equivale a {num(base / smlmv)} salarios mínimos y supera el "
                          f"escalón de {e}: la tarifa de salud pasa de {num(antes * 100, 1)}% a {num(ahora * 100, 1)}% sobre todo "
                          f"el IBC. Ese escalón cuesta {pesos(base * (ahora - antes))} por mes. El límite es {pesos(e * smlmv)}.")
    habitual = tarifa_ibc(tabla, base / smlmv)
    picos = [f for f in con["meses"] if f["tarifa_salud"] > habitual]
    if picos:
        salida.append("Con reforma, la tarifa de salud sube por pagos adicionales en: " + ", ".join(
            f"{MESES[f['mes'] - 1]} ({num(f['tarifa_salud'] * 100, 1)}%, {num(f['ibc_smlmv'], 1)} salarios mínimos)" for f in picos) + ".")
    if d["modo_tope_exenta"] == "acumulado":
        for k in ESCENARIOS:
            m = next((f["mes"] for f in res[k]["meses"] if f["saldo_exenta"] < 1), None)
            if m:
                salida.append(f"{res[k]['escenario']}: la renta exenta del 25% se agota en {MESES[m - 1]}; "
                              "desde ahí la retención sube aunque el salario no cambie.")
    for k in ESCENARIOS:
        r, dec = res[k]["resumen"], res[k]["declaracion"]
        if dec["espacio_tope"] < 1:
            salida.append(f"{res[k]['escenario']}: el tope conjunto está lleno; más deducciones o AFC no bajan el impuesto.")
        if r["saldo_declaracion"] < 0:
            salida.append(f"{res[k]['escenario']}: queda saldo a favor de {pesos(-r['saldo_declaracion'])}. El calendario supone que "
                          "se recupera al declarar; la devolución de la DIAN puede tardar más.")
        if r["anticipo_siguiente"] > 0:
            salida.append(f"{res[k]['escenario']}: hay anticipo de renta por {pesos(r['anticipo_siguiente'])}. Sale de caja al "
                          "declarar y se descuenta en la declaración siguiente.")
    if any(d["anios"][a]["arriendo_mes"] or d["anios"][a]["otros_ingresos"] for a in d["anios"]):
        salida.append("Arriendos y otros ingresos pueden exigir aportes a salud y pensión como independiente. El modelo no los calcula.")
    if any(d["anios"][a]["dividendos"] for a in d["anios"]):
        salida.append("Los dividendos se calculan como utilidades que ya pagaron impuesto en la sociedad.")
    umbral = esc[E27_SIN]["patrimonio_desde_uvt"] * esc[E27_SIN]["uvt"]
    if d["patrimonio_liquido"] >= umbral:
        salida.append(f"Su patrimonio llega a {pesos(umbral)}: sin reforma pagaría impuesto al patrimonio en 2027 y "
                      + ("con reforma no. El modelo no suma ese ahorro." if d["promulgada_en_2026"]
                         else "también con reforma, porque la ley saldría en 2027. El modelo no lo calcula."))
    if not d["promulgada_en_2026"]:
        salida.append("Supuesto activo: la ley se promulga en 2027. La salud y la tabla de retención cambian en 2027, pero el "
                      "impuesto de renta cambia desde 2028. La retención de más vuelve al declarar.")
    if not d["nit_dos_digitos"]:
        salida.append("Sin los dos últimos dígitos del NIT, el pago de la declaración se ubica en octubre.")
    return salida


def informe(d, legales):
    """Everything the interface and the Excel export need."""
    originales, legales = legales, legales_efectivos(d, legales)
    res = simular(d, legales)
    return {
        "escenarios": res, "impacto_gravable": impacto(res),
        "impacto_calendario": impacto(res, "caja_calendario"),
        "desglose": desglose(d, legales), "sensibilidad": sensibilidad(d, originales),
        "ahorro_voluntario": ahorro_voluntario(d, legales, res),
        "calendario": calendario(d, legales, res), "alertas": alertas(d, legales, res),
        "pendientes": d["pendientes"], "verificacion": legales["verificacion"],
    }
