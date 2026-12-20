# 01 — Alcance y PRD (MVP)

## Objetivo
Organizar rutas diarias de reparto (referencia: 25–35 paradas por transportista, incluyendo rutas con desplazamiento por corredor) respetando días de apertura, ventanas horarias, tiempos de descarga, urgencias y trazabilidad de incidencias, sin romper la carga del vehículo.

## En alcance (MVP)
- **Catálogo con autocompletado:** búsqueda por razón social, nombre comercial y dirección; alta manual de clientes/pedidos nuevos.
- **Validación compartida (SAC y Logística):** aprobación/rechazo de altas pendientes con control de concurrencia para evitar solapamientos.
- **Ordenación de rutas:** coste de arco (tiempo estimado con tráfico por franja, espera vs. desvío, progresión de corredor, ventanas y urgentes).
- **Control de carga:** estados de ruta con bloqueo (`CARGA_BLOQUEADA`) para evitar reordenaciones silenciosas tras cargar.
- **Trazabilidad en calle:** registro de observaciones (sin correo) e incidencias con foto de albarán y envío asíncrono por email a Comercial, SAC asignado y Logística.

## Fuera de alcance (v1 / demo)
- OCR automático desde foto de albarán o fachada.
- Navegación GPS nativa dentro de la aplicación (se exporta/apoya en herramientas externas).
- Cálculo automático de SLA de 24–48 h sin integración previa con ERP/fecha real de entrada de pedido.
- Microservicios o integraciones complejas en tiempo real de tráfico minuto a minuto.

## Reglas clave de negocio
- **Prioridad simple:** `URGENTE` (propuesta por transportista, confirmable por Logística) frente a `NORMAL`.
- **Bloqueo de carga:** una vez bloqueada la ruta, los cambios tardíos no reordenan todo el camión por detrás; se gestionan como excepción, reasignación o cola.
- **Fallback de avisos:** si un cliente aún no tiene comercial o SAC asignado al registrar una incidencia, el email sale igualmente a Logística con alerta.