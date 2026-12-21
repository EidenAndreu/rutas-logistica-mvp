from sqlalchemy import select
from sqlalchemy.exc import IntegrityError
from sqlalchemy.orm import Session

from backend.app.models.client import ClientAddress


def create_client_address(db: Session, address: ClientAddress) -> ClientAddress:
    existing = db.scalar(select(ClientAddress.id).where(ClientAddress.id == address.id))
    if existing is not None:
        raise ValueError(f"Ya existe una dirección de entrega con el código {address.id}")

    db.add(address)
    try:
        db.commit()
    except IntegrityError as exc:
        db.rollback()
        raise ValueError(f"Ya existe una dirección de entrega con el código {address.id}") from exc

    db.refresh(address)
    return address