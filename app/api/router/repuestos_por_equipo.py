from typing import List
import uuid

from fastapi import APIRouter, Depends

from app.core.dependencies import (
    CurrentUser,
    SessionDep,
    require_editor,
)
from app.models.usuario import Usuario
from app.schemas.repuesto_por_equipo import (
    RepuestoPorEquipoCreate,
    RepuestoPorEquipoRead,
)
from app.services.repuesto_por_equipo import RepuestoPorEquipoService

router = APIRouter()


@router.post(
    "/",
    response_model=RepuestoPorEquipoRead,
    status_code=201,
)
def asignar_repuesto_a_equipo(
    body: RepuestoPorEquipoCreate,
    session: SessionDep,
    user: CurrentUser,
    _: Usuario = Depends(require_editor),
):
    service = RepuestoPorEquipoService(session)
    result = service.create(body)
    session.commit()
    return result


@router.get(
    "/",
    response_model=List[RepuestoPorEquipoRead],
)
def listar_todas_asignaciones(
    session: SessionDep,
    user: CurrentUser,
):
    service = RepuestoPorEquipoService(session)
    return service.get_all()


@router.get(
    "/{asignacion_id}",
    response_model=RepuestoPorEquipoRead,
)
def obtener_asignacion(
    asignacion_id: uuid.UUID,
    session: SessionDep,
    user: CurrentUser,
):
    service = RepuestoPorEquipoService(session)
    return service.get_by_id(asignacion_id)


@router.get(
    "/repuesto-general/{repuesto_general_id}",
    response_model=List[RepuestoPorEquipoRead],
)
def listar_por_repuesto_general(
    repuesto_general_id: uuid.UUID,
    session: SessionDep,
    user: CurrentUser,
):
    service = RepuestoPorEquipoService(session)
    return service.get_by_repuesto_general(repuesto_general_id)


@router.get(
    "/equipo/{equipo_id}",
    response_model=List[RepuestoPorEquipoRead],
)
def listar_por_equipo(
    equipo_id: uuid.UUID,
    session: SessionDep,
    user: CurrentUser,
):
    service = RepuestoPorEquipoService(session)
    return service.get_by_equipo(equipo_id)


@router.delete("/{asignacion_id}", status_code=204)
def eliminar_asignacion(
    asignacion_id: uuid.UUID,
    session: SessionDep,
    user: CurrentUser,
    _: Usuario = Depends(require_editor),
):
    service = RepuestoPorEquipoService(session)
    service.delete(asignacion_id)
    session.commit()
    return None
