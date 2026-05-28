import uuid
from typing import Optional

from sqlmodel import SQLModel, Field, Relationship


class EquipoCompatibilidad(SQLModel, table=True):
    __tablename__ = "equipos_compatibilidad"

    id: uuid.UUID = Field(
        default_factory=uuid.uuid4,
        primary_key=True,
    )

    componente_id: uuid.UUID = Field(
        foreign_key="equipos.id",
        index=True,
    )
    equipo_destino_id: uuid.UUID = Field(
        foreign_key="equipos.id",
        index=True,
    )
    descripcion: Optional[str] = Field(
        default=None,
        max_length=500,
    )

    componente: Optional["Equipo"] = Relationship(
        back_populates="funciona_en",
        sa_relationship_kwargs={
            "foreign_keys": "[EquipoCompatibilidad.componente_id]",
        },
    )
    equipo_destino: Optional["Equipo"] = Relationship(
        back_populates="componentes_compatibles",
        sa_relationship_kwargs={
            "foreign_keys": "[EquipoCompatibilidad.equipo_destino_id]",
        },
    )
