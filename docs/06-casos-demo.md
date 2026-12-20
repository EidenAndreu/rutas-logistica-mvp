# 06 — Escenarios y casos trampa para la demo

Guion corto para demostrar que el sistema aguanta la operación real (tanto en movilidad como en escritorio) y no solo el camino feliz.

## Caso 1 — Alta en calle y validación sin solapamiento
- **Acción:** `DRIVER` (desde **vista móvil**) da de alta un cliente nuevo en `PENDING` y lo añade como parada provisional.
- **Resultado esperado:** `SAC` y `LOGISTICS` (desde **escritorio**) lo ven en la bandeja compartida; si ambos abren la ficha, aparece aviso suave de revisión y el segundo intento desfasado recibe `409 Conflict` indicando quién validó antes.

## Caso 2 — Urgentes y bloqueo de carga
- **Acción:** `DRIVER` propone `URGENTE` en una parada; `LOGISTICS` revisa y pasa la ruta a `CARGA_BLOQUEADA`.
- **Resultado esperado:** el orden queda congelado para cargar el vehículo.

## Caso 3 — Cambio tardío tras cargar (caso trampa)
- **Acción:** con la ruta en `CARGA_BLOQUEADA`, se intenta marcar otra parada como `URGENTE`.
- **Resultado esperado:** el sistema **no** reordena toda la ruta en silencio; exige confirmación y ofrece excepción al final/desvío, reasignación o cola para la siguiente jornada.

## Caso 4 — Observación vs. incidencia con foto en movilidad
- **Acción:** `DRIVER` registra primero una `OBSERVATION` (*"Entregado en recepción"*) y luego una `INCIDENT` (*"Falta un bulto"*) subiendo una foto de albarán desde la **cámara del móvil** (simulando archivo pesado).
- **Resultado esperado:** la observación no dispara correo; la incidencia comprime/sube la imagen y encola email a Comercial, SAC asignado y Logística. Si se corta el envío por mala cobertura, el texto escrito en el formulario no se pierde.

## Caso 5 — Fallback por falta de asignación
- **Acción:** se registra una `INCIDENT` en un cliente `ACTIVE` sin comercial o sin SAC asignado.
- **Resultado esperado:** el aviso sale igualmente a Logística y queda marcado con alerta de asignación pendiente.

## Caso 6 — Consulta de cartera en movilidad
- **Acción:** `COMMERCIAL` abre el aviso recibido por email desde el **móvil** y consulta la incidencia y la foto del albarán de su cliente.
- **Resultado esperado:** visualiza la tarjeta adaptada a pantalla estrecha, con la foto legible y sin acceso a datos de carteras ajenas.