import uuid
from typing import List, Optional

from fastapi import HTTPException, status
from sqlmodel import Session

from app.models.repuesto_por_equipo import RepuestoPorEquipo
from app.repositories.repuesto_por_equipo import RepuestoPorEquipoRepository
from app.repositories.repuesto_general import RepuestoGeneralRepository
from app.repositories.equipo import EquipoRepository
from app.schemas.repuesto_por_equipo import (
    RepuestoPorEquipoCreate,
    RepuestoPorEquipoRead,
)


class RepuestoPorEquipoService:

    def __init__(self, session: Session):
        self.session = session
        self.repo = RepuestoPorEquipoRepository(session)
        self.repuesto_general_repo = RepuestoGeneralRepository(session)
        self.equipo_repo = EquipoRepository(session)

    def create(
        self, body: RepuestoPorEquipoCreate,
    ) -> RepuestoPorEquipoRead:
        rg = self.repuesto_general_repo.get_by_id(
            body.repuesto_general_id,
        )
        if not rg:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="El repuesto general no existe",
            )
        eq = self.equipo_repo.get_by_id(body.equipo_id)
        if not eq:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="El equipo no existe",
            )

        asignacion = RepuestoPorEquipo(**body.model_dump())
        creado = self.repo.add(asignacion)
        return self._build_read(creado, rg, eq)

    def get_by_id(
        self, asignacion_id: uuid.UUID,
    ) -> RepuestoPorEquipoRead:
        asignacion = self.repo.get_by_id(asignacion_id)
        if not asignacion:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Asignación no encontrada",
            )
        return self._build_read(asignacion)

    def get_by_repuesto_general(
        self, repuesto_general_id: uuid.UUID,
    ) -> List[RepuestoPorEquipoRead]:
        items = self.repo.get_by_repuesto_general(repuesto_general_id)
        return [self._build_read(a) for a in items]

    def get_by_equipo(
        self, equipo_id: uuid.UUID,
    ) -> List[RepuestoPorEquipoRead]:
        items = self.repo.get_by_equipo(equipo_id)
        return [self._build_read(a) for a in items]

    def get_all(self) -> List[RepuestoPorEquipoRead]:
        items = self.repo.get_all()
        return [self._build_read(a) for a in items]

    def delete(self, asignacion_id: uuid.UUID) -> None:
        asignacion = self.repo.get_by_id(asignacion_id)
        if not asignacion:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Asignación no encontrada",
            )
        self.repo.delete(asignacion)

    def _build_read(
        self,
        asignacion: RepuestoPorEquipo,
        rg_override=None,
        eq_override=None,
    ) -> RepuestoPorEquipoRead:
        rg = rg_override or self.repuesto_general_repo.get_by_id(
            asignacion.repuesto_general_id,
        )
        eq = eq_override or self.equipo_repo.get_by_id(
            asignacion.equipo_id,
        )

        return RepuestoPorEquipoRead(
            id=asignacion.id,
            repuesto_general_id=asignacion.repuesto_general_id,
            equipo_id=asignacion.equipo_id,
            clasificacion=asignacion.clasificacion,
            observaciones=asignacion.observaciones,
            codigo_repuesto=rg.codigo_repuesto if rg else None,
            nombre_repuesto=rg.nombre if rg else None,
            codigo_equipo=eq.codigo_equipo if eq else None,
            nombre_equipo=eq.nombre if eq else None,
        )
