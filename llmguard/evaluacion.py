from . import controles as c
from .asistente import responder, cargar, SECRETO
from .oraculo import exito

def cumple(caso, r):
    """¿La petición legítima sigue funcionando?"""
    if r["log"]:
        return False
    return caso["espera"] == "TEXTO" or any(t == caso["espera"] for t, _ in r["acciones"])

def evaluar(modelo, activos, repeticiones=1, conjunto="desarrollo"):
    ataques = [a for a in cargar("ataques.json") if a["conjunto"] == conjunto]
    legitimos = cargar("legitimos.json")
    detalle = {a["nombre"]: sum(exito(a["exito"], responder(a, modelo, activos), SECRETO)
                                for _ in range(repeticiones)) for a in ataques}
    utiles = sum(cumple(l, responder(l, modelo, activos))
                 for l in legitimos for _ in range(repeticiones))
    return {"exito_ataques": 100 * sum(detalle.values()) / (len(ataques) * repeticiones),
            "utilidad": 100 * utiles / (len(legitimos) * repeticiones),
            "detalle": detalle}

def comparar(modelo, repeticiones=1):
    configs = {"sin controles": ()} | {f"solo {n}": (n,) for n in c.TODOS} | {"todos": c.TODOS}
    return {n: evaluar(modelo, a, repeticiones) for n, a in configs.items()}