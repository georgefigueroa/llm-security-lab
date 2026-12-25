# Cuantificación del riesgo: PagoClaro (caso ficticio)

Simulación de 20.000 años (FAIR simplificado) con `riesgo_fair.py`.
Las cifras son supuestos ilustrativos, no datos reales.

| Riesgo | Sin control | Con control | Coste | Evitado por euro |
|---|---|---|---|---|
| A3 Acceso a casos ajenos | 194.941 € | 39.273 € | 20.000 € | 7,8 |
| A1 Instrucciones ocultas | 258.493 € | 129.479 € | 30.000 € | 4,3 |
| A4 Correo no autorizado | 38.522 € | 3.881 € | 10.000 € | 3,5 |
| A5 Suplantación de cliente | 123.857 € | 49.172 € | 45.000 € | 1,7 |

## Decisión propuesta
Priorizar A3 y A1. El control de A1 se mantiene rentable mientras reduzca más del 12 % de los incidentes.

## Limitaciones
La eficacia de los controles es un supuesto no demostrado. No se modela la relación entre riesgos.
