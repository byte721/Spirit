"""Generation config for merch design runs.

Holds per-request settings: garment type, target placement, color palette,
brand kit reference, and model params. Defaults match the most common
case (front-print t-shirt at 12x14 inches).
"""
from __future__ import annotations

from dataclasses import dataclass, field
from enum import StrEnum


class Garment(StrEnum):
    TSHIRT = "tshirt"
    HOODIE = "hoodie"
    LONGSLEEVE = "longsleeve"
    CREWNECK = "crewneck"
    TANK = "tank"
    CAP = "cap"
    TOTE = "tote"
    STICKER = "sticker"


class Placement(StrEnum):
    FRONT_CENTER = "front_center"
    FRONT_POCKET = "front_pocket"
    BACK_CENTER = "back_center"
    LEFT_CHEST = "left_chest"
    SLEEVE = "sleeve"
    HEM = "hem"


@dataclass
class GenerationConfig:
    """Settings for a single design generation."""

    garment: Garment = Garment.TSHIRT
    placement: Placement = Placement.FRONT_CENTER
    width_in: float = 12.0
    height_in: float = 14.0
    bleed_in: float = 0.125
    safe_area_in: float = 0.5
    palette_hex: list[str] = field(default_factory=list)
    brand_kit_id: str | None = None
    seed: int | None = None
    style_strength: float = 0.7

    def render_dimensions(self, dpi: int = 300) -> tuple[int, int]:
        return int(self.width_in * dpi), int(self.height_in * dpi)


