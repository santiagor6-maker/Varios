import argparse
from pathlib import Path

from .analisis import informe
from .excel import a_bytes
from .parametros import ESCENARIOS, RAIZ, cargar_datos, cargar_legales


def main():
    p = argparse.ArgumentParser(prog="simcaja", description="Impacto en caja de la Ley de Rescate Económico")
    p.add_argument("accion", choices=["web", "excel", "resumen"], nargs="?", default="web")
    p.add_argument("--datos", help="archivo YAML; por defecto datos/mis_datos.yaml o el ejemplo")
    p.add_argument("--puerto", type=int, default=8765)
    p.add_argument("--salida", default=str(RAIZ / "salidas" / "impacto_en_caja.xlsx"))
    a = p.parse_args()
    if a.accion == "web":
        from .web import servir
        return servir(a.puerto)
    datos, ruta = cargar_datos(a.datos)
    legales = cargar_legales()
    inf = informe(datos, legales)
    print(f"Datos: {ruta}")
    if a.accion == "excel":
        salida = Path(a.salida)
        salida.parent.mkdir(parents=True, exist_ok=True)
        salida.write_bytes(a_bytes(inf, datos, legales))
        return print(f"Excel: {salida}")
    pesos = lambda x: f"{x:,.0f}".replace(",", ".")
    for c in inf["escenarios"][ESCENARIOS[0]]["resumen"]:
        print(f"{c:24}" + "".join(f"{pesos(inf['escenarios'][k]['resumen'][c]):>16}" for k in ESCENARIOS))
    print(f"\nImpacto por año gravable: {pesos(inf['impacto_gravable'])}")
    print(f"Impacto en caja durante 2027: {pesos(inf['impacto_calendario'])}")
    for x in inf["desglose"]:
        print(f"  {x['causa']:36}{pesos(x['efecto']):>14}")
    for x in inf["alertas"]:
        print("-", x)


if __name__ == "__main__":
    main()
