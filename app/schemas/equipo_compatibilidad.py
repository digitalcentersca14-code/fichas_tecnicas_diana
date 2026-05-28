import uuid
from typing import Optional

from pydantic import BaseModel, ConfigDict, Field


class EquipoCompatibleCreate(BaseModel):
    equipo_destino_id: uuid.UUID
    descripcion: Optional[str] = Field(default=None, max_length=500)


class EquipoCompatibleRead(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: uuid.UUID
    componente_id: uuid.UUID
    equipo_destino_id: uuid.UUID
    codigo_equipo_destino: Optional[str] = None
    nombre_equipo_destino: Optional[str] = None
    descripcion: Optional[str] = None
