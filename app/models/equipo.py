import uuid
from datetime import datetime, timezone
from typing import Optional, List

from sqlmodel import SQLModel, Field, Relationship

from app.models.enums import EstadoEquipoEnum


class Equipo(SQLModel, table=True):
    __tablename__ = "equipos"

    # ── PK ──────────────────────────────────────────────
    id: uuid.UUID = Field(
        default_factory=uuid.uuid4,
        primary_key=True,
    )

    # ── Identificación ──────────────────────────────────
    codigo_equipo: str = Field(
        max_length=50,
        unique=True,
        index=True,
    )
    nombre: str = Field(
        max_length=200,
        index=True,
    )
    descripcion: Optional[str] = Field(default=None)

    # ── Foreign Keys ────────────────────────────────────
    clasificacion_id: Optional[uuid.UUID] = Field(
        default=None,
        foreign_key="clasificaciones_equipo.id",
    )
    equipo_padre_id: Optional[uuid.UUID] = Field(
        default=None,
        foreign_key="equipos.id",
    )
    area_id: Optional[uuid.UUID] = Field(
        default=None,
        foreign_key="areas.id",
    )
    created_by: Optional[uuid.UUID] = Field(
        default=None,
        foreign_key="usuarios.id",
    )
    updated_by: Optional[uuid.UUID] = Field(
        default=None,
        foreign_key="usuarios.id",
    )

    # ── Nivel jerárquico (flexible) ─────────────────────
    nivel: int = Field(default=1)

    # ── Datos de placa / datasheet ──────────────────────
    marca: Optional[str] = Field(default=None, max_length=100)
    modelo: Optional[str] = Field(default=None, max_length=100)
    numero_serie: Optional[str] = Field(default=None, max_length=100)
    potencia: Optional[str] = Field(default=None, max_length=50)
    voltaje: Optional[str] = Field(default=None, max_length=50)
    rpm: Optional[str] = Field(default=None, max_length=50)
    capacidad: Optional[str] = Field(default=None, max_length=50)
    anio_fabricacion: Optional[int] = Field(default=None)
    proveedor: Optional[str] = Field(default=None, max_length=150)
    fecha_adquisicion: Optional[datetime] = Field(default=None)

    # ── Estado ──────────────────────────────────────────
    estado: EstadoEquipoEnum = Field(
        default=EstadoEquipoEnum.OPERATIVO,
        index=True,
    )
    motivo_estado: Optional[str] = Field(default=None)

    # ── Metadatos ───────────────────────────────────────
    observaciones: Optional[str] = Field(default=None)
    created_at: datetime = Field(
        default_factory=lambda: datetime.now(timezone.utc),
    )
    updated_at: datetime = Field(
        default_factory=lambda: datetime.now(timezone.utc),
    )

    # ── Relaciones ──────────────────────────────────────

    # Jerarquía recursiva (padre ↔ hijos)
    equipo_padre: Optional["Equipo"] = Relationship(
        back_populates="sub_equipos",
        sa_relationship_kwargs={
            "remote_side": "[Equipo.id]",
        },
    )
    sub_equipos: List["Equipo"] = Relationship(
        back_populates="equipo_padre",
    )

    # Clasificación
    clasificacion: Optional["ClasificacionEquipo"] = Relationship(
        back_populates="equipos",
    )

    # Área / ubicación
    area: Optional["Area"] = Relationship(
        back_populates="equipos",
    )

    # Fotografías
    fotos: List["Foto"] = Relationship(
        back_populates="equipo",
    )

    # Mantenimientos realizados
    mantenimientos: List["Mantenimiento"] = Relationship(
        back_populates="equipo",
    )

    # Historial de cambios
    historial_cambios: List["HistorialCambio"] = Relationship(
        back_populates="equipo",
    )

    # Repuestos necesarios para este equipo
    repuestos_necesarios: List["EquipoRepuesto"] = Relationship(
        back_populates="equipo",
    )

    # Equipos donde este componente puede funcionar (compatibilidad)
    funciona_en: List["EquipoCompatibilidad"] = Relationship(
        back_populates="componente",
        sa_relationship_kwargs={
            "foreign_keys": "[EquipoCompatibilidad.componente_id]",
        },
    )
    # Componentes que pueden funcionar en este equipo
    componentes_compatibles: List["EquipoCompatibilidad"] = Relationship(
        back_populates="equipo_destino",
        sa_relationship_kwargs={
            "foreign_keys": "[EquipoCompatibilidad.equipo_destino_id]",
        },
    )

    # Repuestos generales asignados a este equipo
    repuestos_asignados: List["RepuestoPorEquipo"] = Relationship(
        back_populates="equipo",
    )
