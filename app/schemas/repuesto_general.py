import uuid
from datetime import datetime
from typing import Optional

from pydantic import BaseModel, ConfigDict, Field


class RepuestoGeneralCreate(BaseModel):
    codigo_repuesto: str = Field(min_length=1, max_length=100)
    nombre: str = Field(min_length=1, max_length=200)
    descripcion: Optional[str] = Field(default=None, max_length=500)

    marca: Optional[str] = Field(default=None, max_length=100)
    modelo: Optional[str] = Field(default=None, max_length=100)
    numero_serie: Optional[str] = Field(default=None, max_length=100)

    cantidad_stock: float = Field(default=0, ge=0)
    ubicacion_almacen: Optional[str] = Field(default=None, max_length=300)
    observaciones: Optional[str] = Field(default=None, max_length=500)


class RepuestoGeneralUpdate(BaseModel):
    codigo_repuesto: Optional[str] = Field(
        default=None, min_length=1, max_length=100,
    )
    nombre: Optional[str] = Field(
        default=None, min_length=1, max_length=200,
    )
    descripcion: Optional[str] = Field(default=None, max_length=500)

    marca: Optional[str] = Field(default=None, max_length=100)
    modelo: Optional[str] = Field(default=None, max_length=100)
    numero_serie: Optional[str] = Field(default=None, max_length=100)

    cantidad_stock: Optional[float] = Field(default=None, ge=0)
    ubicacion_almacen: Optional[str] = Field(default=None, max_length=300)
    observaciones: Optional[str] = Field(default=None, max_length=500)


class RepuestoGeneralRead(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: uuid.UUID
    codigo_repuesto: str
    nombre: str
    descripcion: Optional[str] = None

    marca: Optional[str] = None
    modelo: Optional[str] = None
    numero_serie: Optional[str] = None

    cantidad_stock: float
    ubicacion_almacen: Optional[str] = None
    observaciones: Optional[str] = None

    created_at: datetime
    updated_at: datetime


class RepuestoGeneralList(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: uuid.UUID
    codigo_repuesto: str
    nombre: str
    marca: Optional[str] = None
    modelo: Optional[str] = None
    cantidad_stock: float
    ubicacion_almacen: Optional[str] = None
