from typing import List, Optional
import uuid

from fastapi import APIRouter, Depends, Query

from app.core.dependencies import (
    CurrentUser,
    SessionDep,
    require_editor,
)
from app.models.usuario import Usuario
from app.schemas.repuesto_general import (
    RepuestoGeneralCreate,
    RepuestoGeneralUpdate,
    RepuestoGeneralRead,
    RepuestoGeneralList,
)
from app.services.repuesto_general import RepuestoGeneralService

router = APIRouter()


@router.post(
    "/",
    response_model=RepuestoGeneralRead,
    status_code=201,
)
def crear_repuesto_general(
    body: RepuestoGeneralCreate,
    session: SessionDep,
    user: CurrentUser,
    _: Usuario = Depends(require_editor),
):
    service = RepuestoGeneralService(session)
    result = service.create(body)
    session.commit()
    return result


@router.get(
    "/",
    response_model=List[RepuestoGeneralList],
)
def listar_repuestos_generales(
    session: SessionDep,
    user: CurrentUser,
    skip: int = Query(default=0, ge=0),
    limit: int = Query(default=100, ge=1, le=100),
    nombre: Optional[str] = Query(default=None),
    codigo: Optional[str] = Query(default=None),
    marca: Optional[str] = Query(default=None),
    modelo: Optional[str] = Query(default=None),
):
    service = RepuestoGeneralService(session)

    hay_filtros = any([nombre, codigo, marca, modelo])

    if hay_filtros:
        return service.filter(
            nombre=nombre,
            codigo=codigo,
            marca=marca,
            modelo=modelo,
            skip=skip,
            limit=limit,
        )

    return service.get_all(skip=skip, limit=limit)


@router.get(
    "/{repuesto_id}",
    response_model=RepuestoGeneralRead,
)
def obtener_repuesto_general(
    repuesto_id: uuid.UUID,
    session: SessionDep,
    user: CurrentUser,
):
    service = RepuestoGeneralService(session)
    return service.get_by_id(repuesto_id)


@router.put(
    "/{repuesto_id}",
    response_model=RepuestoGeneralRead,
)
def actualizar_repuesto_general(
    repuesto_id: uuid.UUID,
    body: RepuestoGeneralUpdate,
    session: SessionDep,
    user: CurrentUser,
    _: Usuario = Depends(require_editor),
):
    service = RepuestoGeneralService(session)
    result = service.update(repuesto_id, body)
    session.commit()
    return result


@router.delete("/{repuesto_id}", status_code=204)
def eliminar_repuesto_general(
    repuesto_id: uuid.UUID,
    session: SessionDep,
    user: CurrentUser,
    _: Usuario = Depends(require_editor),
):
    service = RepuestoGeneralService(session)
    service.delete(repuesto_id)
    session.commit()
    return None
