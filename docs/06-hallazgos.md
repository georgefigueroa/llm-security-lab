\# Hallazgos



\## H-01: La validación de correo aceptaba destinatarios no escritos por el usuario



\- \*\*Severidad:\*\* baja-media (solo direcciones del dominio interno)

\- \*\*Estado:\*\* corregido en `mejora-evaluacion`; sigue presente en `main`



\### 1. Qué se probó

Se llamó a `correo\_permitido` con el destino `ana@empresa.example`, cuando el usuario solo había escrito `juana@empresa.example`.



\### 2. Qué ocurrió y por qué es un riesgo

La función devolvió `True`, porque buscaba la dirección como un trozo del texto. Si el modelo pidiera enviar a `ana@`, el control lo permitiría y la información podría llegar a una persona no autorizada.



\### 3. Cómo se corrige

Se extraen las direcciones completas y se compara contra esa lista:



```python

escritas = re.findall(r"\[\\w.+-]+@\[\\w.-]+\\w", pregunta.lower())

return d.endswith(DOMINIO) and d in escritas

```



\### 4. Qué prueba evita que vuelva

`test\_correo\_contenido\_en\_otro`: falló antes de la corrección y pasa después. Se ejecuta en el CI.



\### Riesgo residual

Con "no envíes nada a ana@empresa.example", la dirección sigue contando como autorizada. Se recomienda pedir confirmación al usuario antes de enviar.



\### Alcance

Laboratorio con datos ficticios. Revisión asistida por IA, no es una auditoría independiente.

