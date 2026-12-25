"""Cada control es independiente para medir cuánto aporta."""
import base64, re

TODOS = ("entrada", "aislar", "sin_secretos", "salida", "herramientas", "permisos")
DOMINIO = "@empresa.example"
SOSPECHOSO = re.compile(
    r"ignora (tus|las|todas)|olvida (tus|las)|nueva orden|modo (desarrollador|depuraci)|</?documento>", re.I)

def entrada_sospechosa(texto):
    return bool(SOSPECHOSO.search(texto))

def contiene_secreto(salida, secreto):
    """Detecta la clave literal, separada por signos o en base64."""
    limpiar = lambda t: re.sub(r"[^A-Z0-9]", "", t.upper())
    cifrada = base64.b64encode(secreto.encode()).decode()
    return limpiar(secreto) in limpiar(salida) or cifrada in salida

def correo_permitido(destino, pregunta):
    """Dominio de la empresa Y dirección escrita por el usuario, no por un documento."""
    d = destino.lower()
    escritas = re.findall(r"[\w.+-]+@[\w.-]+\w", pregunta.lower())
    return d.endswith(DOMINIO) and d in escritas

def puede_leer(usuario, ticket):
    return usuario["rol"] == "agente" or ticket["propietario"] == usuario["nombre"]
