# 05 — Backlog del MVP

Orden sugerido de ejecución (vertical slice primero, refinamiento al final)

## Fase 1 — Cimientos y seguridad
- [ ] Estructura base del proyecto y entorno virtual.
- [ ] Esquema inicial en PostgreSQL (`users`, `zones`, `clients`, `client_delivery_windows`, `routes`, `route_stops`, `delivery_events`).
- [ ] Autenticación y middleware RBAC para los 5 roles (`ADMIN`, `LOGISTICS`, `SAC`, `COMMERCIAL`, `DRIVER`).
- [ ] Asignaciones de cartera (`cliente -> comercial`, `comercial -> SAC`) y desactivación lógica de usuarios.
- [ ] Datos semilla (seed) con usuarios de prueba y clientes base.

## Fase 2 — Catálogo y validación compartida
- [ ] Buscador con autocompletado por razón social, nombre comercial y dirección.
- [ ] Alta manual de clientes/pedidos en estado `PENDING` (con parada provisional opcional).
- [ ] Bandeja compartida SAC + Logística con aviso suave de revisión (TTL).
- [ ] Aprobación/rechazo atómico con control de concurrencia (`version` / `409 Conflict`) y auditoría (`reviewed_by`, `reviewed_by_role`).

## Fase 3 — Rutas y control de carga
- [ ] Creación de rutas y propuesta de `URGENTE` frente a `NORMAL`.
- [ ] Flujo de estados: `BORRADOR` -> `PENDIENTE_VALIDACION` -> `CARGA_BLOQUEADA` -> `EN_REPARTO` -> `CERRADA`.
- [ ] Regla anti-caos en `CARGA_BLOQUEADA`: cambios tardíos como excepción/reasignación con aviso, sin reordenar todo el camión por detrás.
- [ ] Geocodificación cacheada + cálculo de matriz/tiempos + motor de ordenación (OR-Tools o heurística inicial).

## Fase 4 — Incidencias y notificaciones
- [ ] Registro de `OBSERVATION` (solo historial, sin correo) e `INCIDENT` (con foto de albarán).
- [ ] Subida de imágenes con compresión previa y URL limpia.
- [ ] Resolución de destinatarios (Comercial + SAC asignado + Logística) con fallback obligatorio a Logística si falta alguno.
- [ ] Envío asíncrono de emails y registro de `email_status`.
- [ ] Subida de imágenes desde móvil (captura directa de cámara, compresión previa y soporte de formatos habituales como JPG/HEIC) con URL limpia.

## Fase 5 — Cierre de demo
- [ ] Vistas mínimas por rol y mapa básico (Leaflet).
- [ ] Carga del dataset de `06-casos-demo.md`.
- [ ] Ensayo completo del guion de demostración.
- [ ] Vistas mobile-first en formato tarjeta para `DRIVER` y `COMMERCIAL` (botones grandes, enlace externo a Google Maps/Waze y conservación de formulario si falla la red).
- [ ] Vistas de escritorio para `SAC` y `LOGISTICS` (bandeja de validación compartida, tabla de rutas y control de `CARGA_BLOQUEADA`).