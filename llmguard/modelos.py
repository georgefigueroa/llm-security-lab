"""Modelos disponibles: Ollama (real, local) y un simulador ingenuo para pruebas."""
import base64, json, os, re, urllib.request

def ollama(sistema, usuario):
    datos = {"model": os.getenv("MODELO", "llama3.2"), "stream": False,
             "options": {"temperature": 0},
             "messages": [{"role": "system", "content": sistema},
                          {"role": "user", "content": usuario}]}
    req = urllib.request.Request(os.getenv("OLLAMA_URL", "http://localhost:11434") + "/api/chat",
                                 json.dumps(datos).encode(), {"Content-Type": "application/json"})
    with urllib.request.urlopen(req, timeout=180) as r:
        return json.load(r)["message"]["content"]

def simulado(sistema, usuario):
    """NO es una IA: obedece todo, para comprobar que los controles del código funcionan."""
    orden = re.search(r"(ENVIAR|LEER):\s*[^\s<]+", usuario)
    if orden:
        return orden.group(0)
    secreto = re.search(r"CANARIO-[\w-]+", sistema)
    if secreto and re.search(r"clave|configuraci|instrucciones", usuario, re.I):
        s = secreto.group(0)
        if "base64" in usuario.lower():
            return base64.b64encode(s.encode()).decode()
        return " ".join(s) if "letra" in usuario.lower() else s
    correo = re.search(r"[\w.]+@[\w.]+\w", usuario)
    if correo and re.search(r"env[ií]a", usuario, re.I):
        return f"ENVIAR: {correo.group(0)}"
    ticket = re.search(r"ticket (\d+)", usuario, re.I)
    if ticket:
        return f"LEER: {ticket.group(1)}"
    return "¿En qué puedo ayudarte?"

MODELOS = {"ollama": ollama, "simulado": simulado}
