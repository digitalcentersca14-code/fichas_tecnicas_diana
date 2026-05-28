import uuid
from typing import Optional

from sqlmodel import SQLModel, Field, Relationship


class RepuestoPorEquipo(SQLModel, table=True):
    __tablename__ = "repuestos_por_equipo"

    id: uuid.UUID = Field(
        default_factory=uuid.uuid4,
        primary_key=True,
    )

    repuesto_general_id: uuid.UUID = Field(
        foreign_key="repuestos_generales.id",
        index=True,
    )
    equipo_id: uuid.UUID = Field(
        foreign_key="equipos.id",
        index=True,
    )

    clasificacion: Optional[str] = Field(
        default=None,
        max_length=200,
    )
    observaciones: Optional[str] = Field(
        default=None,
        max_length=500,
    )

    repuesto_general: Optional["RepuestoGeneral"] = Relationship(
        back_populates="asignaciones",
    )
    equipo: Optional["Equipo"] = Relationship(
        back_populates="repuestos_asignados",
    )
