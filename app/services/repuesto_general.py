import uuid
from typing import List, Optional

from fastapi import HTTPException, status
from sqlmodel import Session

from app.models.repuesto_general import RepuestoGeneral
from app.repositories.repuesto_general import RepuestoGeneralRepository
from app.schemas.repuesto_general import (
    RepuestoGeneralCreate,
    RepuestoGeneralUpdate,
    RepuestoGeneralRead,
    RepuestoGeneralList,
)


class RepuestoGeneralService:

    def __init__(self, session: Session):
        self.session = session
        self.repo = RepuestoGeneralRepository(session)

    def create(self, body: RepuestoGeneralCreate) -> RepuestoGeneralRead:
        existente = self.repo.get_by_codigo(body.codigo_repuesto)
        if existente:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail=(
                    f"Ya existe un repuesto general con código "
                    f"'{body.codigo_repuesto}'"
                ),
            )

        repuesto = RepuestoGeneral(**body.model_dump())
        creado = self.repo.add(repuesto)
        return RepuestoGeneralRead.model_validate(creado)

    def get_by_id(self, repuesto_id: uuid.UUID) -> RepuestoGeneralRead:
        repuesto = self.repo.get_by_id(repuesto_id)
        if not repuesto:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Repuesto general no encontrado",
            )
        return RepuestoGeneralRead.model_validate(repuesto)

    def get_all(
        self,
        skip: int = 0,
        limit: int = 100,
    ) -> List[RepuestoGeneralList]:
        repuestos = self.repo.get_all(skip=skip, limit=limit)
        return [
            RepuestoGeneralList.model_validate(r) for r in repuestos
        ]

    def filter(
        self,
        nombre: Optional[str] = None,
        codigo: Optional[str] = None,
        marca: Optional[str] = None,
        modelo: Optional[str] = None,
        skip: int = 0,
        limit: int = 100,
    ) -> List[RepuestoGeneralList]:
        repuestos = self.repo.filter(
            nombre=nombre,
            codigo=codigo,
            marca=marca,
            modelo=modelo,
            skip=skip,
            limit=limit,
        )
        return [
            RepuestoGeneralList.model_validate(r) for r in repuestos
        ]

    def update(
        self,
        repuesto_id: uuid.UUID,
        body: RepuestoGeneralUpdate,
    ) -> RepuestoGeneralRead:
        repuesto = self.repo.get_by_id(repuesto_id)
        if not repuesto:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Repuesto general no encontrado",
            )

        update_data = body.model_dump(exclude_unset=True)

        if "codigo_repuesto" in update_data:
            nuevo_codigo = update_data["codigo_repuesto"]
            if nuevo_codigo != repuesto.codigo_repuesto:
                existente = self.repo.get_by_codigo(nuevo_codigo)
                if existente:
                    raise HTTPException(
                        status_code=status.HTTP_400_BAD_REQUEST,
                        detail=(
                            f"Ya existe repuesto con código "
                            f"'{nuevo_codigo}'"
                        ),
                    )

        for field, value in update_data.items():
            setattr(repuesto, field, value)

        actualizado = self.repo.save(repuesto)
        return RepuestoGeneralRead.model_validate(actualizado)

    def delete(self, repuesto_id: uuid.UUID) -> None:
        repuesto = self.repo.get_by_id(repuesto_id)
        if not repuesto:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Repuesto general no encontrado",
            )
        self.repo.delete(repuesto)
