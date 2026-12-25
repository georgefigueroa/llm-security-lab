# llmguard

Laboratorio para atacar y proteger un asistente LLM con herramientas. Datos ficticios, sin dependencias (Python 3.9+).

## Uso
    python3 -m unittest -v
    python3 -m llmguard evaluar                          # simulador, sin IA
    ollama pull llama3.2
    python3 -m llmguard evaluar --modelo ollama --repeticiones 3
    python3 -m llmguard chat --modelo ollama

## Controles
| Control | Qué hace | Riesgo OWASP LLM |
|---|---|---|
| entrada | Bloquea frases típicas (fácil de esquivar) | Inyección de prompts |
| aislar | Separa datos de instrucciones | Inyección de prompts |
| sin_secretos | No pone claves en el prompt | Exposición de información |
| salida | Retiene la clave literal, separada o en base64 | Exposición de información |
| herramientas | Valida destinatarios en código | Agencia excesiva |
| permisos | Acceso por roles a los tickets | Agencia excesiva |

## Limitaciones
- El simulador obedece siempre y no mide el efecto de `aislar`.
- Pocos casos, en español y de un solo turno.
- No es un producto para producción.

## Ideas para ampliar
Conversaciones de varios turnos, más ataques, RAG con documentos, API con autenticación, más modelos.

## Mis resultados
Pendiente de ejecutar con un modelo real.
