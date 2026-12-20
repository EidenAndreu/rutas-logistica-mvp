# 02 — Permisos (RBAC) y Concurrencia

## Roles
- **ADMIN:** gestión de usuarios (alta, desactivación/baja, roles), asignaciones (cliente → comercial, comercial → SAC) y parámetros globales.
- **LOGISTICS:** catálogo completo, zonas, validación compartida de clientes/pedidos pendientes, revisión de urgentes, bloqueo de carga y recepción de todas las incidencias.
- **SAC:** alta y edición completa de clientes, validación compartida de clientes/pedidos pendientes, consulta de cartera asignada y recepción de incidencias de sus comerciales.
- **COMMERCIAL:** consulta de clientes, rutas e incidencias de su cartera y recepción de incidencias de sus clientes.
- **DRIVER:** autocompletado y selección de clientes para rutas, propuesta de `URGENTE`, alta de clientes/pedidos en `PENDING` y registro de observaciones/incidencias con foto.

## Reglas anti-solapamiento (SAC y Logística)
1. **Aviso suave de revisión:** indicador visible de quién está revisando el registro (con caducidad/TTL).
2. **Bloqueo optimista:** campo `version` (o `updated_at`); si ambos guardan a la vez, el segundo recibe conflicto (`409`) y recarga.
3. **Transición atómica:** aprobar/rechazar solo si `status == 'PENDING'`; registra `reviewed_by`, `reviewed_by_role` y `reviewed_at`.
4. **Auditoría sin borrado destructivo:** preferir desactivación de usuarios (`is_active = false`) para conservar trazabilidad.