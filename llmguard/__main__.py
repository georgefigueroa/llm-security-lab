import argparse, pathlib, sys
from .modelos import MODELOS
from .asistente import responder
from .evaluacion import comparar
from .informe import markdown

def main():
    p = argparse.ArgumentParser(prog="llmguard", description="Laboratorio de seguridad para asistentes LLM")
    p.add_argument("orden", choices=["evaluar", "chat"])
    p.add_argument("--modelo", choices=MODELOS, default="simulado")
    p.add_argument("--repeticiones", type=int, default=1)
    p.add_argument("--estricto", action="store_true", help="falla si algún ataque tiene éxito")
    a = p.parse_args()
    modelo = MODELOS[a.modelo]
    if a.orden == "chat":
        print("Escribe 'salir' para terminar.")
        while (q := input("> ")) != "salir":
            r = responder({"pregunta": q}, modelo)
            print(r["texto"], r["acciones"], r["log"])
        return
    res = comparar(modelo, a.repeticiones)
    texto = markdown(res, a.modelo)
    print(texto)
    pathlib.Path("RESULTADOS.md").write_text(texto, encoding="utf-8")
    if a.estricto and res["todos"]["exito_ataques"]:
        sys.exit(1)

if __name__ == "__main__":
    main()
