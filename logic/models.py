"""Stammdaten der Linie. Unveränderlich, der Laufzeitzustand liegt woanders."""
from dataclasses import dataclass

@dataclass(frozen=True)
class Config:
    team_number: str

@dataclass(frozen=True)
class Product:
    product_id: str
    name: str
    material_id: str

@dataclass(frozen=True)
class Station:
    station_id: str
    position: int | None            # None = nicht verbaut
    type: str
    processing_time: int
    cleaning_time: int
    buffer_capacity: int | None     # Presse hat keinen Puffer


@dataclass(frozen=True)
class RawBatch:
    batch_no: str
    material_id: str
    quantity: int           # Anfangsmenge
    expiry_tick: int


@dataclass(frozen=True)
class Order:
    order_no: int
    product_id: str
    quantity: int
    arrival_tick: int
    due_tick: int