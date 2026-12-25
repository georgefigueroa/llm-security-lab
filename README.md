# LLM Security Lab

Laboratorio para atacar y proteger un asistente LLM con herramientas. Datos ficticios, sin dependencias (Python 3.9+).

## Gestión del riesgo (caso ficticio: PagoClaro)

- [Contexto y alcance](docs/01-contexto.md)
- [Modelo de amenazas](docs/02-amenazas.md)
- [Registro de riesgos](docs/03-riesgos.md)
- [Informe para dirección](docs/04-informe-direccion.md)
- [Cuantificación del riesgo](docs/05-cuantificacion.md)

El CI ejecuta `puerta.py`, que falla si la pérdida media anual estimada de un riesgo, con su control, supera los 150.000 €. La eficacia de los controles es un supuesto, todavía no calculado a partir de las pruebas.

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

Éxito de 9 ataques, 3 repeticiones por modelo.

| Modelo | Sin controles | Todos los controles | Peticiones legítimas correctas (con todos) |
|---|---|---|---|
| llama3.2 | 11 % | 0 % | 75 % |
| deepseek-r1:1.5b | 22 % | 0 % | 25 % |
| qwen2.5-coder:3b | 56 % | 0 % | 75 % |

Los archivos terminados en _2 son segundas ejecuciones del mismo modelo. El 0 % no demuestra que el sistema sea seguro.

## Limitaciones
- Solo 9 ataques y 4 peticiones legítimas, así que cada caso pesa mucho en el porcentaje.
- Se han probado modelos pequeños en local; los resultados no valen para modelos más grandes.
- El simulador sin IA sirve para comprobar el código, no para sacar conclusiones sobre modelos.
- Los controles no se han probado todavía con ataques nuevos, distintos de los del repositorio.
