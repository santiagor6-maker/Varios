"""Excel export: monthly and yearly detail for the three scenarios."""
from io import BytesIO

from openpyxl import Workbook
from openpyxl.styles import Alignment, Border, Font, PatternFill, Side
from openpyxl.utils import get_column_letter as col

from .analisis import MESES
from .parametros import E27_CON, E27_SIN, ESCENARIOS

PESOS, PCT, NUM = '#,##0;[Red]-#,##0;"-"', "0.00%", "0.00"
CAB = PatternFill("solid", fgColor="1F3A5F")
LINEA = Border(top=Side(style="thin", color="666666"))

RESUMEN = [
    ("Ingresos", "ingresos"), ("Salud", "salud"), ("Pensión y solidaridad", "pension_solidaridad"),
    ("Renta exenta del 25%", "exenta_25"), ("Base gravable", "base_gravable"),
    ("Impuesto de renta", "impuesto"), ("Me queda (año gravable)", "caja_gravable"),
    ("Retenciones del año", "retenciones"), ("Anticipo descontado", "anticipo_descontado"),
    ("Anticipo del año siguiente", "anticipo_siguiente"), ("Saldo al declarar (se paga el año siguiente)", "saldo_declaracion"),
    ("Saldo pagado de la declaración anterior", "saldo_anterior_pagado"),
    ("Caja del año calendario", "caja_calendario"), ("Ahorro en AFC y pensión voluntaria", "ahorro_voluntario"),
]
DECLARACION = [
    ("Ingresos laborales", "ingresos_laborales"), ("Aportes obligatorios", "aportes"),
    ("Cesantías consignadas", "cesantias"), ("Intereses de cesantías", "intereses_cesantias"),
    ("Arriendos y otros ingresos", "arriendos_y_otros"), ("Costos y gastos", "costos"),
    ("Deducciones", "deducciones"), ("AFC y pensión voluntaria", "afc"),
    ("Cesantías exentas", "cesantias_exentas"), ("Renta exenta del 25%", "exenta_25"),
    ("Límite conjunto", "limite_conjunto"), ("Exentas y deducciones usadas", "beneficios_usados"),
    ("Espacio libre en el límite", "espacio_tope"), ("Dependientes y factura electrónica (fuera del límite)", "fuera_del_tope"),
    ("Base gravable", "base_gravable"), ("Dividendos", "dividendos"),
    ("Impuesto sobre dividendos", "impuesto_dividendos"), ("Impuesto de renta", "impuesto"),
]
MENSUAL = [  # title, value getter or formula template with {r}
    ("Salario", lambda f: f["pagos"]["salario"], PESOS),
    ("Otros pagos", lambda f: f["bruto"] - f["pagos"]["salario"] - f["pagos"]["prima_legal"], PESOS),
    ("Prima legal", lambda f: f["pagos"]["prima_legal"], PESOS),
    ("Total pagos", "=B{r}+C{r}+D{r}", PESOS),
    ("IBC", lambda f: f["ibc"], PESOS),
    ("IBC en salarios mínimos", lambda f: f["ibc_smlmv"], NUM),
    ("Tarifa de salud", lambda f: f["tarifa_salud"], PCT),
    ("Salud", "=F{r}*H{r}", PESOS),
    ("Pensión", lambda f: f["pension"], PESOS),
    ("Solidaridad", lambda f: f["solidaridad"], PESOS),
    ("Renta exenta 25%", lambda f: f["exenta"], PESOS),
    ("Base de retención", lambda f: f["base_retencion"], PESOS),
    ("Porcentaje fijo", lambda f: f["porcentaje"], PCT),
    ("Retención", lambda f: f["retencion"], PESOS),
    ("Neto de nómina", "=E{r}-I{r}-J{r}-K{r}-O{r}", PESOS),
    ("Otros ingresos netos de costos", lambda f: f["otros_ingresos"], PESOS),
    ("Otras retenciones", lambda f: f["otras_retenciones"], PESOS),
    ("Caja del mes", "=P{r}+Q{r}-R{r}", PESOS),
]


def _hoja(wb, titulo, encabezado, filas, formatos=None, nota=None):
    ws = wb.create_sheet(titulo)
    ws.append(encabezado)
    for c in ws[1]:
        c.font, c.fill = Font(bold=True, color="FFFFFF"), CAB
        c.alignment = Alignment(wrap_text=True, vertical="center", horizontal="left" if c.column == 1 else "center")
    for fila in filas:
        ws.append(fila)
        for c in ws[ws.max_row][1:]:
            c.number_format = (formatos or {}).get(c.column, PESOS)
    ws.freeze_panes = "B2"
    for i in range(1, ws.max_column + 1):
        largo = max((len(str(c.value)) for c in ws[col(i)] if c.value is not None and not str(c.value).startswith("=")), default=8)
        ws.column_dimensions[col(i)].width = min(max(13, largo + 2 if i == 1 else 13), 52)
    if nota:
        ws.append([])
        ws.append([nota])
        ws.cell(ws.max_row, 1).font = Font(italic=True, color="666666")
    return ws


def _texto(ws):
    for fila in ws.iter_rows(min_row=2):
        for c in fila:
            c.alignment = Alignment(wrap_text=True, vertical="top")


def libro(inf, d, legales):
    wb = Workbook()
    wb.remove(wb.active)
    esc = inf["escenarios"]
    nombres = [esc[k]["escenario"] for k in ESCENARIOS]

    def comparar(titulo, campos, origen, nota=None):
        filas = [[t] + [esc[k][origen][c] for k in ESCENARIOS] + [f"=D{i}-C{i}"] for i, (t, c) in enumerate(campos, 2)]
        return _hoja(wb, titulo, ["Pesos"] + nombres + ["Efecto de la reforma"], filas, nota=nota)

    ws = comparar("Resumen", RESUMEN, "resumen",
                  "La retención es un anticipo del impuesto: no se suman. Estimación; no reemplaza a un contador.")
    for i, (_, c) in enumerate(RESUMEN, 2):
        if c in ("caja_gravable", "caja_calendario"):
            for x in ws[i]:
                x.font, x.border = Font(bold=True), LINEA

    for k in ESCENARIOS:
        filas = [[MESES[f["mes"] - 1].capitalize()] + [v.format(r=r) if isinstance(v, str) else v(f) for _, v, _ in MENSUAL]
                 for r, f in enumerate(esc[k]["meses"], 2)]
        ws = _hoja(wb, "Mes " + esc[k]["escenario"].replace(" ", " ")[:27], ["Mes"] + [t for t, _, _ in MENSUAL],
                   filas, {i: f for i, (_, _, f) in enumerate(MENSUAL, 2)})
        total = ["Total"] + [f"=SUM({col(i)}2:{col(i)}13)" if f is PESOS else None for i, (_, _, f) in enumerate(MENSUAL, 2)]
        ws.append(total)
        for c in ws[14]:
            c.font, c.border, c.number_format = Font(bold=True), LINEA, PESOS
        ws.row_dimensions[1].height = 45

    comparar("Declaración anual", DECLARACION, "declaracion")

    n = len(inf["desglose"]) + 1
    ws = _hoja(wb, "Desglose", ["Causa", "Efecto en caja"],
               [[x["causa"], x["efecto"]] for x in inf["desglose"]] + [["Total", f"=SUM(B2:B{n})"]],
               nota="Cada causa se mide con las anteriores ya aplicadas; cambiar el orden cambia el reparto, no el total.")
    ws.cell(n + 1, 1).font = ws.cell(n + 1, 2).font = Font(bold=True)

    filas = [[g, x["caso"] + (" (actual)" if x["actual"] else ""), x["caja_sin"], x["caja_con"], None]
             for g, casos in inf["sensibilidad"].items() for x in casos]
    for i, f in enumerate(filas, 2):
        f[4] = f"=D{i}-C{i}"
    ws = _hoja(wb, "Sensibilidad", ["Variable", "Caso", "Me queda sin reforma", "Me queda con reforma", "Impacto"], filas)
    ws.column_dimensions["B"].width = 32

    cal = inf["calendario"]
    filas = []
    for i in range(12):
        s, c = (cal["escenarios"][k]["meses"][i] for k in (E27_SIN, E27_CON))
        r = i + 2
        filas.append([f"{MESES[i].capitalize()} 2027", s["caja"], c["caja"], s["declaracion"],
                      f"=B{r}-D{r}", f"=C{r}-D{r}", f"=F{r}-E{r}"])
    filas.append(["Total 2027"] + [f"=SUM({x}2:{x}13)" for x in "BCDEFG"])
    s, c = (cal["escenarios"][k]["saldo_2027"] for k in (E27_SIN, E27_CON))
    filas.append(["Declaración pagada en 2028", None, None, None, -s, -c, "=F15-E15"])
    ws = _hoja(wb, "Calendario de caja", ["Mes", "Caja sin reforma", "Caja con reforma", "Declaración de 2026",
               "Disponible sin reforma", "Disponible con reforma", "Diferencia"], filas,
               nota=f"Fechas de declaración: {cal['fecha_2027'] or 'falta el NIT'} y {cal['fecha_2028'] or 'falta el NIT'}. "
                    "Confirme los plazos con la DIAN.")
    for c in ws[14]:
        c.font, c.border = Font(bold=True), LINEA

    filas = []
    for p in ("uvt", "salario_minimo", "ibc_max_smlmv", "limite_no_salarial", "pension", "salud", "solidaridad", "exenta_25",
              "tope_conjunto", "dependiente_adicional", "dependiente_387", "dividendos", "tabla_renta", "tabla_retencion"):
        filas.append([p] + [v if isinstance(v := legales["escenarios"][k][p], (int, float)) else str(v) for k in ESCENARIOS])
    ws = _hoja(wb, "Parámetros legales", ["Parámetro"] + nombres, filas, {2: "General", 3: "General", 4: "General"})
    for x in "BCD":
        ws.column_dimensions[x].width = 48
    _texto(ws)

    filas = [["Alerta", x] for x in inf["alertas"]] + [["Dato pendiente", x] for x in inf["pendientes"]]
    filas += [["Verificación legal", f"{v['punto']}: {v['estado']}. {v['detalle']}"] for v in inf["verificacion"]]
    ws = _hoja(wb, "Alertas y pendientes", ["Tipo", "Detalle"], filas)
    ws.column_dimensions["A"].width, ws.column_dimensions["B"].width = 20, 120
    _texto(ws)

    for ws in wb:
        ws.sheet_view.showGridLines = False
        ws.page_setup.orientation, ws.page_setup.fitToWidth, ws.page_setup.fitToHeight = "landscape", 1, 0
        ws.sheet_properties.pageSetUpPr.fitToPage = True
    return wb


def a_bytes(inf, d, legales):
    b = BytesIO()
    libro(inf, d, legales).save(b)
    return b.getvalue()
