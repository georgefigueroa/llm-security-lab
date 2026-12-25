"""Falla si el riesgo residual supera el apetito aprobado (caso ficticio)."""
import sys
from riesgo_fair import RIESGOS, simular

APETITO = 150_000  # perdida media anual maxima por riesgo, en euros

excedidos = []
for nombre, r in RIESGOS.items():
    residual = simular(r["frec"], r["perdida"], r["eficacia"])
    if residual > APETITO:
        excedidos.append(f"{nombre}: {residual:,.0f}")

if excedidos:
    print("BLOQUEADO, supera el apetito:", *excedidos, sep="\n")
    sys.exit(1)
print("APROBADO: todos los riesgos dentro del apetito")
