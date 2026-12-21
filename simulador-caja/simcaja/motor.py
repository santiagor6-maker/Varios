"""Cash-flow engine: monthly payroll, yearly return and cash by calendar year.

No legal value lives here; every rate, cap and table comes from `legal`.
"""
from .parametros import E26, E27_CON, E27_SIN, ESCENARIOS


def impuesto_tabla(tabla, base_uvt):
    """Marginal table -> tax in UVT."""
    desde, tarifa, suma = next(f for f in reversed(tabla) if base_uvt > f[0] or f[0] == 0)
    return max(0.0, base_uvt - desde) * tarifa + suma


def tarifa_ibc(tabla, smlmv):
    """Rate for an IBC in minimum wages. It applies to the whole IBC."""
    x = round(smlmv, 9)
    return next(t for desde, incluye, t in reversed(tabla) if x > desde or (incluye and x == desde))


def salario_mes(d, anio, mes):
    s = d["salario_2026"]
    return s * (1 + d["aumento_2027"]) if anio == 2027 and mes >= d["mes_aumento"] else s


def pagos_mes(d, anio, mes):
    salario = salario_mes(d, anio, mes)
    p = {"salario": salario, "salarial": 0.0, "no_salarial": 0.0, "no_cotiza": 0.0, "prima_legal": 0.0}
    for x in d["pagos"]:
        if x["mes"] == mes:
            p[x["tipo"]] += x["valor"] if "valor" in x else x["salarios"] * salario
    return p


def aportes_mes(p, legal, solidaridad):
    base = p["salario"] + p["salarial"]
    exceso = max(0.0, p["no_salarial"] - legal["limite_no_salarial"] * (base + p["no_salarial"]))
    ibc = min(base + exceso, legal["ibc_max_smlmv"] * legal["salario_minimo"])
    x = ibc / legal["salario_minimo"]
    t = tarifa_ibc(legal["salud"], x)
    return {
        "ibc": ibc, "ibc_smlmv": x, "tarifa_salud": t,
        "salud": ibc * t, "pension": ibc * legal["pension"],
        "solidaridad": ibc * tarifa_ibc(solidaridad, x),
    }


def deducciones_mes(a, bruto, legal):
    """Art. 387 deductions plus AFC / voluntary pension for one month."""
    u = legal["uvt"]
    dep = legal["dependiente_387"]
    ded = min(a["intereses_vivienda_mes"], legal["intereses_vivienda_uvt_mes"] * u)
    ded += min(a["medicina_prepagada_mes"], legal["medicina_prepagada_uvt_mes"] * u)
    if a["dependiente_387"]:
        ded += min(dep["tarifa"] * bruto, dep["tope_uvt_mes"] * u)
    vol = legal["afc_pension_voluntaria"]
    afc = min(a["afc_mes"] + a["pension_voluntaria_mes"], vol["tarifa"] * bruto, vol["tope_uvt"] * u / 12)
    return ded, afc


def simular_meses(d, legal, extra_pensional=None):
    """Everything about each month except the withholding itself."""
    a = d["anios"][str(legal["anio"])]
    filas = []
    for mes in range(1, 13):
        p = pagos_mes(d, legal["anio"], mes)
        sol = legal["solidaridad"]
        if extra_pensional and legal["anio"] == extra_pensional["anio"] and mes >= extra_pensional["desde_mes"]:
            sol = extra_pensional["solidaridad"]
        ap = aportes_mes(p, legal, sol)
        bruto = sum(p.values())
        aportes = ap["salud"] + ap["pension"] + ap["solidaridad"]
        ded, afc = deducciones_mes(a, bruto, legal)
        filas.append({"mes": mes, "pagos": p, "bruto": bruto, **ap, "aportes": aportes,
                      "neto_aportes": bruto - aportes, "deducciones": ded, "afc": afc})
    return filas


def porcentaje_fijo(ventana, legal, uvt=None):
    """Procedure 2 rate from a 12-month window (art. 386 ET)."""
    u = uvt or legal["uvt"]
    neto = sum(f["neto_aportes"] for f in ventana)
    otras = sum(f["deducciones"] + f["afc"] for f in ventana)
    ex, tope = legal["exenta_25"], legal["tope_conjunto"]
    exenta = min(ex["tarifa"] * max(0.0, neto - otras), ex["tope_uvt"] * u)
    resta = min(otras + exenta, tope["tarifa"] * neto, tope["tope_uvt"] * u)
    base = (neto - resta) / 13 / u
    return impuesto_tabla(legal["tabla_retencion"], base) / base if base > 0 else 0.0


def aplicar_retencion(filas, d, legal, pct):
    """Add base, exempt income, withholding and net pay to each month."""
    a = d["anios"][str(legal["anio"])]
    u, ex, tope = legal["uvt"], legal["exenta_25"], legal["tope_conjunto"]
    saldo_ex, saldo_tope = ex["tope_uvt"] * u, tope["tope_uvt"] * u
    acumulado = d["modo_tope_exenta"] == "acumulado"
    for f in filas:
        prima = f["pagos"]["prima_legal"] if d["procedimiento"] == 1 else 0.0
        neto = f["neto_aportes"] - prima
        disp_ex = saldo_ex if acumulado else ex["tope_uvt"] * u / 12
        disp_tope = saldo_tope if acumulado else tope["tope_uvt"] * u / 12
        otras = f["deducciones"] + f["afc"]
        exenta = min(ex["tarifa"] * max(0.0, neto - otras), disp_ex)
        resta = min(otras + exenta, tope["tarifa"] * neto, disp_tope)
        exenta = max(0.0, min(exenta, resta - otras))
        base = neto - resta
        base_prima = 0.0
        if prima:
            ex_prima = min(ex["tarifa"] * prima, disp_ex - exenta, disp_tope - resta)
            base_prima = prima - ex_prima
            exenta += ex_prima
            resta += ex_prima
        saldo_ex -= exenta
        saldo_tope -= resta
        if d["procedimiento"] == 1:
            ret = sum(impuesto_tabla(legal["tabla_retencion"], b / u) * u for b in (base, base_prima))
            f["porcentaje"] = None
        else:
            f["porcentaje"] = pct[0 if f["mes"] <= 6 else 1]
            ret = base * f["porcentaje"]
        f["observada"] = f["mes"] in a["retenciones"]
        f.update(exenta=exenta, resta=resta, base_retencion=base + base_prima, saldo_exenta=saldo_ex,
                 retencion_calculada=ret, retencion=a["retenciones"].get(f["mes"], ret))
        f["neto"] = f["neto_aportes"] - f["retencion"]
    return filas


def porcentajes_implicitos(filas_sin_ret, d, legal):
    """Rates implied by the withholdings the user actually saw. None when there are none."""
    prueba = aplicar_retencion([dict(f) for f in filas_sin_ret], d, legal, (0.0, 0.0))
    salida = []
    for sem in (range(1, 7), range(7, 13)):
        v = sorted(f["retencion"] / f["base_retencion"] for f in prueba
                   if f["mes"] in sem and f["observada"] and f["base_retencion"] > 0)
        n = len(v)
        salida.append(None if not n else (v[(n - 1) // 2] + v[n // 2]) / 2)
    return salida


def parte_exenta_cesantias(legal, promedio_uvt):
    return next(p for hasta, p in legal["cesantias_exentas"] if hasta is None or promedio_uvt <= hasta)


def declaracion(filas, d, legal, voluntario_extra=0.0):
    """Yearly income tax return."""
    a, u = d["anios"][str(legal["anio"])], legal["uvt"]
    laboral = sum(f["bruto"] for f in filas)
    aportes = sum(f["aportes"] for f in filas)
    ces = a["cesantias_consignadas"]
    int_ces = ces * legal["interes_cesantias"]
    salarial = [f["pagos"]["salario"] + f["pagos"]["salarial"] for f in filas]
    ces_exenta = (ces + int_ces) * parte_exenta_cesantias(legal, sum(salarial[-6:]) / 6 / u)
    arriendo, otros = a["arriendo_mes"] * 12, a["otros_ingresos"]
    costos = min(a["costos_arriendo_mes"] * 12, arriendo) + min(a["costos_otros_ingresos"], otros)

    renta_laboral = laboral + ces + int_ces - aportes
    ingreso_neto = renta_laboral + arriendo + otros
    ded = sum(f["deducciones"] for f in filas) + a["gmf_pagado"] * legal["gmf_deducible"]
    vol = legal["afc_pension_voluntaria"]
    afc = min(sum(f["afc"] for f in filas) + voluntario_extra,
              vol["tarifa"] * (laboral + arriendo + otros), vol["tope_uvt"] * u)
    ex = legal["exenta_25"]
    exenta = min(ex["tarifa"] * max(0.0, renta_laboral - ded - afc - ces_exenta), ex["tope_uvt"] * u)
    tope = legal["tope_conjunto"]
    limite = min(tope["tarifa"] * ingreso_neto, tope["tope_uvt"] * u)
    solicitado = ded + afc + ces_exenta + exenta
    dep, fe = legal["dependiente_adicional"], legal["factura_electronica"]
    fuera = min(a["dependientes_adicionales"], dep["maximo"]) * dep["uvt"] * u
    fuera += min(a["compras_factura_electronica"] * fe["tarifa"], fe["tope_uvt"] * u)
    base = max(0.0, ingreso_neto - costos - min(solicitado, limite) - fuera)

    div, reg = a["dividendos"], legal["dividendos"]
    sobre = max(0.0, div - reg["desde_uvt"] * u) * reg["tarifa"]
    tabla = legal["tabla_renta"]
    imp_div = sobre if reg["modo"] == "separada" else (
        max(0.0, (impuesto_tabla(tabla, (base + div) / u) - impuesto_tabla(tabla, base / u)) * u - sobre))
    bruto_imp = impuesto_tabla(tabla, base / u) * u + imp_div
    r = legal["redondeo_impuesto"]
    marginal = next(f[1] for f in reversed(tabla) if base / u > f[0] or f[0] == 0)
    return {
        "ingresos_laborales": laboral, "aportes": aportes, "cesantias": ces, "intereses_cesantias": int_ces,
        "arriendos_y_otros": arriendo + otros, "costos": costos, "dividendos": div,
        "deducciones": ded, "afc": afc, "cesantias_exentas": ces_exenta, "exenta_25": exenta,
        "limite_conjunto": limite, "beneficios_usados": min(solicitado, limite),
        "espacio_tope": max(0.0, limite - solicitado), "fuera_del_tope": fuera,
        "base_gravable": base, "impuesto_dividendos": imp_div,
        "impuesto": round(bruto_imp / r) * r, "tarifa_marginal": marginal,
    }


def otros_flujos(d, anio):
    """Non-payroll cash by month: (income net of costs, tax withheld)."""
    a = d["anios"][str(anio)]
    filas = {}
    for m in range(1, 13):
        ing = a["arriendo_mes"] - a["costos_arriendo_mes"]
        ret = a["arriendo_mes"] * a["retencion_arriendo"]
        if m == a["otros_ingresos_mes"]:
            ing += a["otros_ingresos"] - a["costos_otros_ingresos"]
            ret += a["retencion_otros"]
        if m == a["dividendos_mes"]:
            ing += a["dividendos"]
            ret += a["retencion_dividendos"]
        filas[m] = [ing, ret]
    return filas


def cerrar_anio(filas, d, legal, saldo_anterior, anticipo_anterior, pct, impuesto_anterior=None):
    anio, decl = legal["anio"], declaracion(filas, d, legal)
    otros = otros_flujos(d, anio)
    otros[1][0] += decl["intereses_cesantias"]
    for f in filas:
        f["otros_ingresos"], f["otras_retenciones"] = otros[f["mes"]]
        f["caja"] = f["neto"] + f["otros_ingresos"] - f["otras_retenciones"]
    suma = lambda k: sum(f[k] for f in filas)
    ret_total = suma("retencion") + suma("otras_retenciones")
    niveles = legal["anticipo_renta"]
    # Each scenario year is one more year filing a return.
    n = min(max(1, d["anios_declarando"] + anio - 2026), len(niveles))
    # Art. 807 ET lets the taxpayer use the two-year average when it is lower.
    imp = decl["impuesto"]
    base_anticipo = imp if impuesto_anterior is None else min(imp, (imp + impuesto_anterior) / 2)
    anticipo = max(0.0, niveles[n - 1] * base_anticipo - ret_total)
    saldo = decl["impuesto"] - ret_total - anticipo_anterior + anticipo
    ingresos = suma("bruto") + suma("otros_ingresos")
    return {
        "escenario": legal["nombre"], "anio": anio, "meses": filas, "declaracion": decl,
        "porcentajes": pct if d["procedimiento"] == 2 else None,
        "resumen": {
            "ingresos": ingresos, "salud": suma("salud"),
            "pension_solidaridad": suma("pension") + suma("solidaridad"),
            "exenta_25": decl["exenta_25"], "base_gravable": decl["base_gravable"],
            "impuesto": decl["impuesto"],
            "caja_gravable": ingresos - suma("aportes") - decl["impuesto"],
            "retenciones": ret_total, "anticipo_descontado": anticipo_anterior,
            "anticipo_siguiente": anticipo, "saldo_declaracion": saldo,
            "saldo_anterior_pagado": saldo_anterior,
            "caja_calendario": ingresos - suma("aportes") - ret_total - saldo_anterior,
            "ahorro_voluntario": 12 * (d["anios"][str(anio)]["afc_mes"] + d["anios"][str(anio)]["pension_voluntaria_mes"]),
        },
    }


def simular(d, legales):
    """Run the three scenarios. `d` must come from parametros.normalizar."""
    if not d["residente_fiscal"]:
        raise ValueError("El modelo solo cubre residentes fiscales: a un no residente no le aplica la tabla del art. 241")
    legales = legales_efectivos(d, legales)
    esc = legales["escenarios"]
    pens = legales["reforma_pensional"] if d["reforma_pensional"] else None
    meses = {k: simular_meses(d, esc[k], pens) for k in ESCENARIOS}
    m26 = meses[E26]
    elige = lambda *v: next(x for x in v if x is not None)

    # Months before 2026 are unknown, so the same month of the following year stands in for them.
    dado = d["anios"]["2026"]["porcentaje_fijo"]
    implic = porcentajes_implicitos(m26, d, esc[E26]) if d["procedimiento"] == 2 else [None, None]
    pct = {E26: (elige(dado["s1"], implic[0], porcentaje_fijo(m26, esc[E26], legales["uvt_2025"])),
                 elige(dado["s2"], implic[1], porcentaje_fijo(m26, esc[E26])))}
    dado = d["anios"]["2027"]["porcentaje_fijo"]
    for k in (E27_SIN, E27_CON):
        # December 2026 rate: law and UVT of 2026, unless the new law forces a recalculation.
        ley_dic = esc[E26]
        if k == E27_CON and d["recalcular_porcentaje_enero_2027"]:
            ley_dic = {**esc[k], "uvt": esc[E26]["uvt"]}
        ventana_jun = m26[5:] + meses[k][:5]
        pct[k] = (elige(dado["s1"], porcentaje_fijo(m26, ley_dic)),
                  elige(dado["s2"], porcentaje_fijo(ventana_jun, esc[k])))

    res = {}
    for k in ESCENARIOS:
        aplicar_retencion(meses[k], d, esc[k], pct[k])
        previo = res[E26]["resumen"] if k != E26 else None
        res[k] = cerrar_anio(meses[k], d, esc[k],
                             previo["saldo_declaracion"] if previo else d["saldo_declaracion_2025"],
                             previo["anticipo_siguiente"] if previo else d["anticipo_2026"], pct[k],
                             previo["impuesto"] if previo else None)
    return res


def legales_efectivos(d, legales):
    """Period taxes change only from the year after promulgation (art. 338 of the Constitution)."""
    if d["promulgada_en_2026"]:
        return legales
    esc = legales["escenarios"]
    con = {**esc[E27_CON], **{k: esc[E27_SIN][k] for k in legales["claves_de_periodo"]}}
    return {**legales, "escenarios": {**esc, E27_CON: con}}


def impacto(res, clave="caja_gravable"):
    return res[E27_CON]["resumen"][clave] - res[E27_SIN]["resumen"][clave]
