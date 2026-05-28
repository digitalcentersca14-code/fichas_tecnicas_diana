import uuid
from typing import Optional, List

from sqlmodel import Session, select

from app.models.repuesto_por_equipo import RepuestoPorEquipo


class RepuestoPorEquipoRepository:

    def __init__(self, session: Session):
        self.session = session

    def add(
        self, asignacion: RepuestoPorEquipo,
    ) -> RepuestoPorEquipo:
        self.session.add(asignacion)
        self.session.flush()
        self.session.refresh(asignacion)
        return asignacion

    def get_by_id(
        self, asignacion_id: uuid.UUID,
    ) -> Optional[RepuestoPorEquipo]:
        return self.session.get(RepuestoPorEquipo, asignacion_id)

    def get_by_repuesto_general(
        self, repuesto_general_id: uuid.UUID,
    ) -> List[RepuestoPorEquipo]:
        stmt = (
            select(RepuestoPorEquipo)
            .where(
                RepuestoPorEquipo.repuesto_general_id == repuesto_general_id,
            )
            .order_by(RepuestoPorEquipo.clasificacion)
        )
        return list(self.session.exec(stmt).all())

    def get_by_equipo(
        self, equipo_id: uuid.UUID,
    ) -> List[RepuestoPorEquipo]:
        stmt = (
            select(RepuestoPorEquipo)
            .where(RepuestoPorEquipo.equipo_id == equipo_id)
            .order_by(RepuestoPorEquipo.clasificacion)
        )
        return list(self.session.exec(stmt).all())

    def get_all(self) -> List[RepuestoPorEquipo]:
        stmt = select(RepuestoPorEquipo).order_by(
            RepuestoPorEquipo.clasificacion,
        )
        return list(self.session.exec(stmt).all())

    def delete(self, asignacion: RepuestoPorEquipo) -> None:
        self.session.delete(asignacion)
        self.session.flush()
