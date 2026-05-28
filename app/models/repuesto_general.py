import uuid
from datetime import datetime, timezone
from typing import Optional, List

from sqlmodel import SQLModel, Field, Relationship


class RepuestoGeneral(SQLModel, table=True):
    __tablename__ = "repuestos_generales"

    id: uuid.UUID = Field(
        default_factory=uuid.uuid4,
        primary_key=True,
    )

    codigo_repuesto: str = Field(
        max_length=100,
        unique=True,
        index=True,
    )
    nombre: str = Field(max_length=200, index=True)
    descripcion: Optional[str] = Field(default=None, max_length=500)

    marca: Optional[str] = Field(default=None, max_length=100)
    modelo: Optional[str] = Field(default=None, max_length=100)
    numero_serie: Optional[str] = Field(default=None, max_length=100)

    cantidad_stock: float = Field(default=0)
    ubicacion_almacen: Optional[str] = Field(default=None, max_length=300)
    observaciones: Optional[str] = Field(default=None, max_length=500)

    created_at: datetime = Field(
        default_factory=lambda: datetime.now(timezone.utc),
    )
    updated_at: datetime = Field(
        default_factory=lambda: datetime.now(timezone.utc),
    )

    asignaciones: List["RepuestoPorEquipo"] = Relationship(
        back_populates="repuesto_general",
    )
    registros_como_repuesto: List["MantenimientoRepuesto"] = Relationship(
        back_populates="repuesto",
    )
