"""Prompt expansion for merch.

Most users type 'cool dragon t-shirt' and expect something printable. The
expander turns short prompts into structured prompts that include garment
context, placement constraints, color palette, and print-friendly style
modifiers like 'bold lines, high contrast, no fine gradients'.
"""
from __future__ import annotations

import logging
from dataclasses import dataclass

from spirit.generators.config import Garment, GenerationConfig, Placement

log = logging.getLogger(__name__)


GARMENT_CONTEXT = {
    Garment.TSHIRT: "screen-printed t-shirt graphic",
    Garment.HOODIE: "screen-printed hoodie graphic",
    Garment.LONGSLEEVE: "screen-printed long sleeve graphic",
    Garment.CREWNECK: "screen-printed crewneck graphic",
    Garment.TANK: "screen-printed tank top graphic",
    Garment.CAP: "embroidered cap design",
    Garment.TOTE: "screen-printed tote bag design",
    Garment.STICKER: "die-cut vinyl sticker design",
}

PLACEMENT_HINT = {
    Placement.FRONT_CENTER: "centered composition, balanced",
    Placement.FRONT_POCKET: "small pocket-print scale, tight composition",
    Placement.BACK_CENTER: "large back-print scale, bold composition",
    Placement.LEFT_CHEST: "small left-chest scale, simple icon-style",
    Placement.SLEEVE: "vertical sleeve composition",
    Placement.HEM: "horizontal hem strip composition",
}


@dataclass
class ExpandedPrompt:
    final_prompt: str
    negative_prompt: str
    notes: list[str]


def expand(user_prompt: str, config: GenerationConfig) -> ExpandedPrompt:
    """Take a short user prompt + config and produce a full generation prompt."""
    notes: list[str] = []

    parts = [user_prompt.strip()]
    parts.append(GARMENT_CONTEXT[config.garment])
    parts.append(PLACEMENT_HINT[config.placement])

    if config.palette_hex:
        palette = ", ".join(config.palette_hex)
        parts.append(f"limited color palette: {palette}")
        notes.append(f"locked to {len(config.palette_hex)} colors for screen print")

    parts.append("vector style, bold lines, high contrast")
    parts.append("transparent background")
    parts.append("printable, no fine gradients, no photorealism")

    final = ". ".join(parts)

    negative = (
        "photorealistic, photo, gradient mesh, busy detail, low contrast, "
        "small text, halftone dots, watermark, signature, frame, border"
    )

    if config.brand_kit_id:
        notes.append(f"brand kit applied: {config.brand_kit_id}")

    return ExpandedPrompt(final_prompt=final, negative_prompt=negative, notes=notes)






