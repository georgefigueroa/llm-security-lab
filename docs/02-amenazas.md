\# Modelo de amenazas: PagoClaro (caso ficticio)



```mermaid

flowchart LR

&#x20; A\[Agente de soporte] --> B\[Asistente]

&#x20; D\[Documentos externos] -->|no confiable| B

&#x20; B <--> M\[Modelo de IA]

&#x20; B --> T\[(Tickets)]

&#x20; B --> C\[Envío de correo]

```



| ID | STRIDE | Amenaza | Control actual | Pendiente |

|---|---|---|---|---|

| A1 | Manipulación | Instrucciones ocultas en un documento | entrada, aislar | Más ataques |

| A2 | Divulgación | El modelo revela una clave | sin\_secretos, salida | Otras codificaciones |

| A3 | Divulgación | Un agente ve tickets ajenos | permisos | Revisar roles |

| A4 | Elevación de privilegios | Correo no autorizado | herramientas | Aprobación humana |

| A5 | Suplantación | Alguien se hace pasar por un cliente | Ninguno | Verificar identidad |

| A6 | Repudio | No se sabe quién pidió una acción | Ninguno | Auditoría |

| A7 | Denegación de servicio | Exceso de peticiones | Ninguno | Límite de uso |

