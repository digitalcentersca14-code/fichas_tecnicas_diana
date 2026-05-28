import uuid
from typing import Optional, List

from sqlmodel import Session, select, col, and_

from app.models.repuesto_general import RepuestoGeneral


class RepuestoGeneralRepository:

    def __init__(self, session: Session):
        self.session = session

    def add(self, repuesto: RepuestoGeneral) -> RepuestoGeneral:
        self.session.add(repuesto)
        self.session.flush()
        self.session.refresh(repuesto)
        return repuesto

    def get_by_id(
        self, repuesto_id: uuid.UUID,
    ) -> Optional[RepuestoGeneral]:
        return self.session.get(RepuestoGeneral, repuesto_id)

    def get_by_codigo(
        self, codigo: str,
    ) -> Optional[RepuestoGeneral]:
        stmt = select(RepuestoGeneral).where(
            RepuestoGeneral.codigo_repuesto == codigo,
        )
        return self.session.exec(stmt).first()

    def get_all(
        self,
        skip: int = 0,
        limit: int = 100,
    ) -> List[RepuestoGeneral]:
        stmt = (
            select(RepuestoGeneral)
            .offset(skip)
            .limit(limit)
            .order_by(RepuestoGeneral.nombre)
        )
        return list(self.session.exec(stmt).all())

    def filter(
        self,
        nombre: Optional[str] = None,
        codigo: Optional[str] = None,
        marca: Optional[str] = None,
        modelo: Optional[str] = None,
        skip: int = 0,
        limit: int = 100,
    ) -> List[RepuestoGeneral]:
        conditions = []

        if nombre is not None:
            conditions.append(col(RepuestoGeneral.nombre).contains(nombre))
        if codigo is not None:
            conditions.append(
                col(RepuestoGeneral.codigo_repuesto).contains(codigo),
            )
        if marca is not None:
            conditions.append(col(RepuestoGeneral.marca).contains(marca))
        if modelo is not None:
            conditions.append(col(RepuestoGeneral.modelo).contains(modelo))

        stmt = select(RepuestoGeneral)
        if conditions:
            stmt = stmt.where(and_(*conditions))
        stmt = stmt.offset(skip).limit(limit).order_by(RepuestoGeneral.nombre)
        return list(self.session.exec(stmt).all())

    def save(self, repuesto: RepuestoGeneral) -> RepuestoGeneral:
        self.session.flush()
        self.session.refresh(repuesto)
        return repuesto

    def delete(self, repuesto: RepuestoGeneral) -> None:
        self.session.delete(repuesto)
        self.session.flush()
