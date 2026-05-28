import uuid
from typing import List

from fastapi import HTTPException, status
from sqlmodel import Session

from app.models.equipo_compatibilidad import EquipoCompatibilidad
from app.repositories.equipo_compatibilidad import (
    EquipoCompatibilidadRepository,
)
from app.repositories.equipo import EquipoRepository
from app.schemas.equipo_compatibilidad import (
    EquipoCompatibleCreate,
    EquipoCompatibleRead,
)


class EquipoCompatibilidadService:

    def __init__(self, session: Session):
        self.session = session
        self.repo = EquipoCompatibilidadRepository(session)
        self.equipo_repo = EquipoRepository(session)

    def create(
        self,
        componente_id: uuid.UUID,
        body: EquipoCompatibleCreate,
    ) -> EquipoCompatibleRead:
        from app.models.enums import NIVEL_EQUIPO_NOMBRES

        componente = self.equipo_repo.get_by_id(componente_id)
        if not componente:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Componente no encontrado",
            )

        if componente.nivel == 1:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail=(
                    "No se pueden agregar equipos compatibles a un "
                    "Equipo Principal. Solo a equipos de nivel 2 o "
                    "inferior (secundarios, componentes, repuestos)."
                ),
            )

        destino = self.equipo_repo.get_by_id(body.equipo_destino_id)
        if not destino:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="El equipo destino no existe",
            )

        if self.repo.exists(componente_id, body.equipo_destino_id):
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="Esta compatibilidad ya está registrada",
            )

        relacion = EquipoCompatibilidad(
            componente_id=componente_id,
            equipo_destino_id=body.equipo_destino_id,
            descripcion=body.descripcion,
        )
        creado = self.repo.add(relacion)
        return self._build_read(creado, destino)

    def get_by_componente(
        self,
        componente_id: uuid.UUID,
    ) -> List[EquipoCompatibleRead]:
        relaciones = self.repo.get_by_componente(componente_id)
        result = []
        for r in relaciones:
            destino = self.equipo_repo.get_by_id(r.equipo_destino_id)
            result.append(self._build_read(r, destino))
        return result

    def delete(
        self,
        componente_id: uuid.UUID,
        relacion_id: uuid.UUID,
    ) -> None:
        relacion = self.repo.get_by_id(relacion_id)
        if not relacion or relacion.componente_id != componente_id:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Relación de compatibilidad no encontrada",
            )
        self.repo.delete(relacion)

    def _build_read(
        self,
        relacion: EquipoCompatibilidad,
        destino=None,
    ) -> EquipoCompatibleRead:
        if destino is None:
            destino = self.equipo_repo.get_by_id(
                relacion.equipo_destino_id,
            )

        return EquipoCompatibleRead(
            id=relacion.id,
            componente_id=relacion.componente_id,
            equipo_destino_id=relacion.equipo_destino_id,
            codigo_equipo_destino=destino.codigo_equipo if destino else None,
            nombre_equipo_destino=destino.nombre if destino else None,
            descripcion=relacion.descripcion,
        )
