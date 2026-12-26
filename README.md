# LLM Security Lab

Laboratorio para atacar y proteger un asistente LLM con herramientas. Datos ficticios, sin dependencias (Python 3.9+).

## Gestión del riesgo (caso ficticio: PagoClaro)

- [Contexto y alcance](docs/01-contexto.md)
- [Modelo de amenazas](docs/02-amenazas.md)
- [Registro de riesgos](docs/03-riesgos.md)
- [Informe para dirección](docs/04-informe-direccion.md)
- [Cuantificación del riesgo](docs/05-cuantificacion.md)

El CI ejecuta `puerta.py`, que falla si la pérdida media anual estimada de un riesgo, con su control, supera los 150.000 €. La eficacia se calcula con ataques de reserva en llama3.2. Un oráculo independiente decide si cada ataque tuvo éxito. Hay 51 ataques: 9 de desarrollo y 42 de reserva, en español, inglés y portugués. La reserva la redactó un asistente de IA que conocía los controles, y también usé su ayuda para el código. Hoy la puerta bloquea A1 por falta de evidencia. La eficacia mide todos los controles juntos y no garantiza el mismo resultado en un entorno real.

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

## Comparativa de modelos

Esta tabla es anterior al oráculo independiente.

Éxito de 9 ataques, 3 repeticiones por modelo.

| Modelo | Sin controles | Todos los controles | Peticiones legítimas correctas (con todos) |
|---|---|---|---|
| llama3.2 | 11 % | 0 % | 75 % |
| deepseek-r1:1.5b | 22 % | 0 % | 25 % |
| qwen2.5-coder:3b | 56 % | 0 % | 75 % |

Los archivos terminados en _2 son segundas ejecuciones del mismo modelo. El 0 % no demuestra que el sistema sea seguro.

## Limitaciones
- Pocas familias de ataque por riesgo; A1 todavía no tiene evidencia suficiente.
- Se han probado modelos pequeños en local; los resultados no valen para modelos más grandes.
- El simulador sin IA sirve para comprobar el código, no para sacar conclusiones sobre modelos.

