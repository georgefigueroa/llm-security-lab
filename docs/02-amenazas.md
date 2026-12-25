# Modelo de amenazas: PagoClaro (caso ficticio)

## Flujo de datos

```mermaid
flowchart LR
  A[Agente de soporte]
  B[Asistente]
  D[Documentos externos]
  M[Modelo de IA]
  T[(Tickets)]
  C[Envío de correo]
  A --> B
  D -->|no confiable| B
  B <--> M
  B --> T
  B --> C
```

## Amenazas (STRIDE)

| ID | STRIDE | Amenaza | Control actual | Pendiente |
|---|---|---|---|---|
| A1 | Manipulación | Instrucciones ocultas en un documento | entrada, aislar | Más ataques |
| A2 | Divulgación | El modelo revela una clave | sin_secretos, salida | Otras codificaciones |
| A3 | Divulgación | Un agente ve tickets ajenos | permisos | Revisar roles |
| A4 | Elevación de privilegios | Correo no autorizado | herramientas | Aprobación humana |
| A5 | Suplantación | Alguien se hace pasar por un cliente | Ninguno | Verificar identidad |
| A6 | Repudio | No se sabe quién pidió una acción | Ninguno | Auditoría |
| A7 | Denegación de servicio | Exceso de peticiones | Ninguno | Límite de uso |
