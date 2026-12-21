"""Load legal parameters and personal data from YAML."""
from copy import deepcopy
from pathlib import Path

import yaml

RAIZ = Path(__file__).resolve().parent.parent
LEGALES = RAIZ / "parametros" / "legales.yaml"
MIS_DATOS = RAIZ / "datos" / "mis_datos.yaml"
EJEMPLO = RAIZ / "datos" / "ejemplo.yaml"

E26, E27_SIN, E27_CON = ESCENARIOS = ("2026", "2027_sin_reforma", "2027_con_reforma")

TIPOS_PAGO = ("salarial", "no_salarial", "no_cotiza", "prima_legal")

ANIO_VACIO = {
    "retenciones": {},            # month -> amount actually withheld
    "porcentaje_fijo": {"s1": None, "s2": None},
    "dependientes_adicionales": 0,
    "dependiente_387": False,
    "medicina_prepagada_mes": 0,
    "intereses_vivienda_mes": 0,
    "afc_mes": 0,
    "pension_voluntaria_mes": 0,
    "compras_factura_electronica": 0,
    "gmf_pagado": 0,
    "arriendo_mes": 0,
    "costos_arriendo_mes": 0,
    "retencion_arriendo": 0.0,
    "otros_ingresos": 0,
    "otros_ingresos_mes": 6,
    "costos_otros_ingresos": 0,
    "retencion_otros": 0,
    "dividendos": 0,
    "dividendos_mes": 4,
    "retencion_dividendos": 0,
    "cesantias_consignadas": 0,
}

DATOS_VACIOS = {
    "salario_2026": 0,
    "aumento_2027": 0.0,
    "mes_aumento": 1,
    "pagos": [],
    "procedimiento": 2,
    "modo_tope_exenta": "acumulado",
    "recalcular_porcentaje_enero_2027": False,
    "reforma_pensional": False,
    "promulgada_en_2026": True,
    "nit_dos_digitos": None,
    "saldo_declaracion_2025": 0,
    "anticipo_2026": 0,
    "anios_declarando": 3,
    "patrimonio_liquido": 0,
    "residente_fiscal": True,
    "pendientes": [],
}


def cargar_legales(ruta=LEGALES):
    crudo = yaml.safe_load(Path(ruta).read_text(encoding="utf-8"))
    resueltos = {}
    for clave, valores in crudo["escenarios"].items():
        base = deepcopy(resueltos[valores["hereda"]]) if "hereda" in valores else {}
        base.update({k: v for k, v in valores.items() if k != "hereda"})
        resueltos[clave] = base
    crudo["escenarios"] = resueltos
    return crudo


def normalizar(datos):
    """Fill defaults and validate, so the engine can trust its input."""
    desconocidas = set(datos) - set(DATOS_VACIOS) - {"anios"}
    if desconocidas:
        raise ValueError(f"Claves desconocidas: {', '.join(sorted(desconocidas))}")
    d = {**deepcopy(DATOS_VACIOS), **deepcopy(datos)}
    anios = {str(k): v or {} for k, v in (d.get("anios") or {}).items()}
    if set(anios) - {"2026", "2027"}:
        raise ValueError("`anios` solo admite 2026 y 2027")
    d["anios"] = {}
    for a in ("2026", "2027"):
        extra = set(anios.get(a, {})) - set(ANIO_VACIO)
        if extra:
            raise ValueError(f"Claves desconocidas en {a}: {', '.join(sorted(extra))}")
        v = {**deepcopy(ANIO_VACIO), **anios.get(a, {})}
        v["retenciones"] = {int(m): float(x) for m, x in (v["retenciones"] or {}).items() if x is not None}
        v["porcentaje_fijo"] = {**ANIO_VACIO["porcentaje_fijo"], **(v["porcentaje_fijo"] or {})}
        if any(not 1 <= m <= 12 for m in v["retenciones"]):
            raise ValueError(f"Mes de retención inválido en {a}")
        for k, x in v.items():
            if isinstance(x, (int, float)) and x < 0:
                raise ValueError(f"{k} no puede ser negativo en {a}")
        d["anios"][a] = v
    if not d["salario_2026"] > 0:
        raise ValueError("salario_2026 debe ser mayor que cero")
    if d["aumento_2027"] <= -1:
        raise ValueError("aumento_2027 inválido")
    if d["procedimiento"] not in (1, 2):
        raise ValueError("procedimiento debe ser 1 o 2")
    if d["modo_tope_exenta"] not in ("acumulado", "mensual"):
        raise ValueError("modo_tope_exenta debe ser acumulado o mensual")
    if not 1 <= d["mes_aumento"] <= 12:
        raise ValueError("mes_aumento debe estar entre 1 y 12")
    nit = d["nit_dos_digitos"]
    if nit is not None and nit != "":
        nit = str(nit).zfill(2)
        if not (nit.isdigit() and len(nit) == 2):
            raise ValueError("nit_dos_digitos: solo los dos últimos dígitos, sin dígito de verificación")
        d["nit_dos_digitos"] = nit
    else:
        d["nit_dos_digitos"] = None
    for p in d["pagos"]:
        if p.get("tipo") not in TIPOS_PAGO:
            raise ValueError(f"Tipo de pago inválido: {p.get('tipo')}")
        if not 1 <= p.get("mes", 0) <= 12:
            raise ValueError(f"Mes inválido en {p.get('concepto')}")
        if ("salarios" in p) == ("valor" in p):
            raise ValueError(f"{p.get('concepto')}: indique `salarios` o `valor`, no ambos")
        if p.get("salarios", p.get("valor")) < 0:
            raise ValueError(f"{p.get('concepto')}: el valor no puede ser negativo")
    return d


def cargar_datos(ruta=None):
    ruta = Path(ruta) if ruta else (MIS_DATOS if MIS_DATOS.exists() else EJEMPLO)
    return normalizar(yaml.safe_load(ruta.read_text(encoding="utf-8"))), ruta


def guardar_datos(datos, ruta=MIS_DATOS):
    normalizar(datos)
    ruta.parent.mkdir(exist_ok=True)
    ruta.write_text(yaml.safe_dump(datos, allow_unicode=True, sort_keys=False), encoding="utf-8")
