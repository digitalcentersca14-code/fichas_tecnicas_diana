import uuid
from typing import Optional, List

from sqlmodel import Session, select

from app.models.equipo_compatibilidad import EquipoCompatibilidad


class EquipoCompatibilidadRepository:

    def __init__(self, session: Session):
        self.session = session

    def add(
        self, relacion: EquipoCompatibilidad,
    ) -> EquipoCompatibilidad:
        self.session.add(relacion)
        self.session.flush()
        self.session.refresh(relacion)
        return relacion

    def get_by_id(
        self, relacion_id: uuid.UUID,
    ) -> Optional[EquipoCompatibilidad]:
        return self.session.get(EquipoCompatibilidad, relacion_id)

    def get_by_componente(
        self, componente_id: uuid.UUID,
    ) -> List[EquipoCompatibilidad]:
        stmt = (
            select(EquipoCompatibilidad)
            .where(
                EquipoCompatibilidad.componente_id == componente_id,
            )
            .order_by(EquipoCompatibilidad.descripcion)
        )
        return list(self.session.exec(stmt).all())

    def get_by_equipo_destino(
        self, equipo_destino_id: uuid.UUID,
    ) -> List[EquipoCompatibilidad]:
        stmt = (
            select(EquipoCompatibilidad)
            .where(
                EquipoCompatibilidad.equipo_destino_id == equipo_destino_id,
            )
            .order_by(EquipoCompatibilidad.descripcion)
        )
        return list(self.session.exec(stmt).all())

    def exists(
        self, componente_id: uuid.UUID, equipo_destino_id: uuid.UUID,
    ) -> bool:
        stmt = select(EquipoCompatibilidad).where(
            EquipoCompatibilidad.componente_id == componente_id,
            EquipoCompatibilidad.equipo_destino_id == equipo_destino_id,
        )
        return self.session.exec(stmt).first() is not None

    def delete(self, relacion: EquipoCompatibilidad) -> None:
        self.session.delete(relacion)
        self.session.flush()
