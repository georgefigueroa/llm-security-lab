"""Falla si el riesgo residual, con eficacia medida, supera el apetito."""
import json, pathlib, sys
from calcular_eficacia import huella
from riesgo_fair import RIESGOS, simular

APETITO = 150_000
archivo = pathlib.Path(__file__).resolve().parent / "eficacia.json"
if not archivo.exists():
    sys.exit("BLOQUEADO: falta eficacia.json")
datos = json.loads(archivo.read_text(encoding="utf-8"))
if datos["huella"] != huella():
    sys.exit("BLOQUEADO: el código o los datos cambiaron; vuelve a medir")

excedidos = []
for nombre, r in RIESGOS.items():
    eficacia = datos["riesgos"].get(nombre, {}).get("eficacia", 0.0)
    residual = simular(r["frec"], r["perdida"], eficacia)
    if residual > APETITO:
        excedidos.append(f"{nombre}: {residual:,.0f}")

if excedidos:
    sys.exit("BLOQUEADO, supera el apetito:\n" + "\n".join(excedidos))
print("APROBADO: todos los riesgos dentro del apetito")