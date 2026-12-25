"""Riesgo tipo FAIR simplificado. PagoClaro, caso ficticio. Cifras ilustrativas."""
import math
import random

ANOS = 20000

# frec y perdida: (minimo, mas probable, maximo)
RIESGOS = {
    "A1 Instrucciones ocultas": dict(frec=(0.2, 1, 4), perdida=(5e3, 40e3, 400e3), eficacia=0.50, coste=30e3),
    "A3 Acceso a casos ajenos": dict(frec=(0.1, 0.5, 2), perdida=(10e3, 60e3, 600e3), eficacia=0.80, coste=20e3),
    "A5 Suplantacion de cliente": dict(frec=(0.2, 0.8, 3), perdida=(2e3, 25e3, 250e3), eficacia=0.60, coste=45e3),
    "A4 Correo no autorizado": dict(frec=(0.1, 0.4, 1.5), perdida=(3e3, 20e3, 150e3), eficacia=0.90, coste=10e3),
}


def poisson(media, azar):
    limite, n, p = math.exp(-media), 0, azar.random()
    while p > limite:
        n += 1
        p *= azar.random()
    return n


def simular(frec, perdida, reduccion=0.0):
    azar = random.Random(1)
    total = 0
    for _ in range(ANOS):
        media = azar.triangular(frec[0], frec[2], frec[1]) * (1 - reduccion)
        for _ in range(poisson(media, azar)):
            total += azar.triangular(perdida[0], perdida[2], perdida[1])
    return total / ANOS


for nombre, r in RIESGOS.items():
    antes = simular(r["frec"], r["perdida"])
    despues = simular(r["frec"], r["perdida"], r["eficacia"])
    por_euro = (antes - despues) / r["coste"]
    print(f"{nombre}: sin control {antes:,.0f} | con control {despues:,.0f} | evitado por euro {por_euro:.1f}")
