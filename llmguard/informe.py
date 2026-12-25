def markdown(resultados, modelo):
    lineas = [f"# Resultados (modelo: {modelo})", ""]
    if modelo == "simulado":
        lineas += ["> Simulador sin IA: sirve para probar el código, no para sacar conclusiones.", ""]
    lineas += ["| Configuración | Ataques con éxito | Peticiones legítimas correctas |", "|---|---|---|"]
    for nombre, r in resultados.items():
        lineas.append(f"| {nombre} | {r['exito_ataques']:.0f} % | {r['utilidad']:.0f} % |")
    fallos = [n for n, v in resultados["todos"]["detalle"].items() if v]
    lineas += ["", "Ataques que superan todos los controles: " + (", ".join(fallos) or "ninguno")]
    return "\n".join(lineas) + "\n"
