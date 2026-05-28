import uuid
from typing import Optional

from pydantic import BaseModel, ConfigDict, Field


class RepuestoPorEquipoCreate(BaseModel):
    repuesto_general_id: uuid.UUID
    equipo_id: uuid.UUID
    clasificacion: Optional[str] = Field(default=None, max_length=200)
    observaciones: Optional[str] = Field(default=None, max_length=500)


class RepuestoPorEquipoRead(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: uuid.UUID
    repuesto_general_id: uuid.UUID
    equipo_id: uuid.UUID
    clasificacion: Optional[str] = None
    observaciones: Optional[str] = None

    codigo_repuesto: Optional[str] = None
    nombre_repuesto: Optional[str] = None
    codigo_equipo: Optional[str] = None
    nombre_equipo: Optional[str] = None
