# Informe para dirección: asistente de IA de PagoClaro (caso ficticio)

## Recomendación
No poner el asistente en producción todavía. Autorizar un piloto interno con datos ficticios mientras se cierran los riesgos altos.

## Riesgos principales
1. Un documento externo puede manipular al asistente.
2. Un empleado podría acceder a casos que no le corresponden.
3. Alguien podría hacerse pasar por un cliente y obtener sus datos.

## Qué se ha probado
En laboratorio, con 9 ataques y tres modelos pequeños, sin controles tuvieron éxito entre el 11 % y el 56 %. Con todos los controles, ninguno. Son pocas pruebas y no garantizan la seguridad.

## Decisiones que se piden
- Asignar un responsable de seguridad del asistente.
- Exigir aprobación humana antes de enviar correos.
- Verificar la identidad del cliente antes de mostrar sus datos.
- Registrar todas las acciones del asistente.

## Criterios para pasar a producción
- Riesgos altos mitigados y revisados.
- Al menos 50 ataques probados, sin fugas de datos.
- Plan de respuesta a incidentes aprobado.
