from datetime import datetime, timezone
from sqlalchemy import select
from sqlalchemy.exc import IntegrityError
from sqlalchemy.orm import Session

from backend.app.models.client import ClientAddress
from backend.app.models.route import Route, RouteStop
from backend.app.models.zone import Zone

ALLOWED_ROUTE_ROLES = {"LOGISTICA", "ADMIN"}
ALLOWED_STATUSES = {
    "BORRADOR",
    "EN_REVISION",
    "CARGA_BLOQUEADA",
    "APROBADA",
    "EN_REPARTO",
    "COMPLETADA",
}


class RouteConflictError(Exception):
    """Se produce cuando la versión optimista no coincide con la actual en BD."""


class RoutePermissionError(Exception):
    """Se produce cuando el rol no tiene permisos para la operación."""


class RouteValidationError(Exception):
    """Se produce por datos inválidos, duplicados o transiciones no permitidas."""


def _ensure_role(role: str) -> None:
    normalized = role.strip().upper()
    if normalized not in ALLOWED_ROUTE_ROLES:
        raise RoutePermissionError(f"El rol '{role}' no tiene permisos para gestionar rutas")


def _get_route_or_raise(db: Session, route_id: int) -> Route:
    route = db.get(Route, route_id)
    if route is None:
        raise RouteValidationError(f"No existe la ruta con id {route_id}")
    return route


def create_route(
    db: Session,
    *,
    code: str,
    route_date,
    zone_id: int,
    role: str,
    driver_id: int | None = None,
    notes: str | None = None,
) -> Route:
    _ensure_role(role)

    if db.get(Zone, zone_id) is None:
        raise RouteValidationError(f"No existe la zona con id {zone_id}")

    route = Route(
        code=code.strip(),
        route_date=route_date,
        zone_id=zone_id,
        driver_id=driver_id,
        notes=notes,
        status="BORRADOR",
        version=1,
    )
    db.add(route)
    try:
        db.commit()
    except IntegrityError as exc:
        db.rollback()
        raise RouteValidationError(f"Ya existe una ruta con el código '{code}'") from exc

    db.refresh(route)
    return route


def transition_route_status(
    db: Session,
    *,
    route_id: int,
    new_status: str,
    expected_version: int,
    role: str,
    reviewer_user_id: int | None = None,
    notes: str | None = None,
) -> Route:
    _ensure_role(role)
    status_upper = new_status.strip().upper()
    if status_upper not in ALLOWED_STATUSES:
        raise RouteValidationError(f"Estado de ruta no válido: '{new_status}'")

    route = _get_route_or_raise(db, route_id)
    if route.version != expected_version:
        raise RouteConflictError(
            f"Conflicto de versión en ruta {route_id}: esperada {expected_version}, actual {route.version}"
        )

    route.status = status_upper
    route.reviewed_by_role = role.strip().upper()
    route.reviewed_by_user_id = reviewer_user_id
    route.reviewed_at = datetime.now(timezone.utc)
    if notes is not None:
        route.notes = notes
    route.version += 1

    db.commit()
    db.refresh(route)
    return route


def add_route_stop(
    db: Session,
    *,
    route_id: int,
    client_address_id: int,
    sequence: int,
    expected_route_version: int,
    role: str,
    delivery_notes: str | None = None,
) -> RouteStop:
    _ensure_role(role)
    if sequence < 1:
        raise RouteValidationError("La secuencia de parada debe ser mayor o igual que 1")

    route = _get_route_or_raise(db, route_id)
    if route.version != expected_route_version:
        raise RouteConflictError(
            f"Conflicto de versión en ruta {route_id}: esperada {expected_route_version}, actual {route.version}"
        )
    if route.status == "CARGA_BLOQUEADA":
        raise RouteValidationError("No se pueden añadir paradas mientras la ruta está en CARGA_BLOQUEADA")

    if db.get(ClientAddress, client_address_id) is None:
        raise RouteValidationError(f"No existe la dirección de entrega con código {client_address_id}")

    duplicate_address = db.scalar(
        select(RouteStop.id).where(
            RouteStop.route_id == route_id,
            RouteStop.client_address_id == client_address_id,
        )
    )
    if duplicate_address is not None:
        raise RouteValidationError(
            f"La dirección {client_address_id} ya está asignada a la ruta {route_id}"
        )

    stop = RouteStop(
        route_id=route_id,
        client_address_id=client_address_id,
        sequence=sequence,
        delivery_notes=delivery_notes,
        version=1,
    )
    route.version += 1
    db.add(stop)

    try:
        db.commit()
    except IntegrityError as exc:
        db.rollback()
        raise RouteValidationError(
            f"Ya existe una parada en la secuencia {sequence} para la ruta {route_id}"
        ) from exc

    db.refresh(stop)
    return stop