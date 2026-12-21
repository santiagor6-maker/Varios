# Simulador de impacto en caja: Ley de Rescate Económico

Calcula mes a mes ingresos, salud, pensión, retención e impuesto de renta, y compara 2026 real, 2027 sin reforma y 2027 con reforma. Todo corre en su equipo.

## Uso

```bash
pip install -r requirements.txt
```

```bash
cp datos/ejemplo.yaml datos/mis_datos.yaml
```

```bash
python -m simcaja
```

Abra http://127.0.0.1:8765. También puede usar `python -m simcaja excel`, `python -m simcaja resumen` y `python -m pytest`.

## Datos personales

Git ignora todo lo que haya en `datos/`, salvo `ejemplo.yaml`, que es ficticio. Las pruebas con ingresos reales leen `datos/pruebas_locales.yaml` (valores esperados) y `datos/pruebas_datos.yaml` (supuestos). Si faltan, se omiten.

## Estructura

| Archivo | Contenido |
|---|---|
| `parametros/legales.yaml` | Valores legales por escenario, con su norma y el estado de cada verificación |
| `simcaja/motor.py` | Cálculo mensual, declaración anual y caja |
| `simcaja/analisis.py` | Desglose, sensibilidad, AFC, calendario y alertas |
| `simcaja/excel.py`, `simcaja/web.py` | Exportación e interfaz |

## Supuestos del modelo

- **Tope del 25% en la retención.** `acumulado` lo aplica hasta agotar el tope anual; `mensual` usa 1/12 cada mes. Los ejemplos publicados por El Tiempo solo se reproducen con `mensual`.
- **Porcentaje fijo del procedimiento 2.** Sale, en este orden, del dato que usted escriba, de las retenciones observadas o del cálculo del art. 386. Los meses anteriores a 2026 se reemplazan por el mismo mes de 2026.
- **Fecha de promulgación.** Si la ley sale en 2027, los cambios de renta quedan para 2028. La salud y la tabla de retención cambian en 2027.
- **Cesantías.** La consignación paga impuesto en la parte no exenta, pero no cuenta como caja. Los intereses sí.
- **AFC y pensión voluntaria.** Cuentan como ahorro propio, no como gasto.
- **Fuera del modelo:** aportes como independiente, impuesto al patrimonio, dividendos no gravados en la sociedad y ganancias ocasionales.

Los resultados son estimaciones y no reemplazan la revisión de un contador.
