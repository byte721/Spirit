"""Tests for GenerationConfig."""
from __future__ import annotations

from spirit.generators.config import Garment, GenerationConfig, Placement


def test_default_dimensions_are_300_dpi():
    config = GenerationConfig()
    w, h = config.render_dimensions()
    assert w == 12 * 300
    assert h == 14 * 300


def test_custom_dpi_dimensions():
    config = GenerationConfig(width_in=10.0, height_in=10.0)
    w, h = config.render_dimensions(dpi=150)
    assert w == 1500
    assert h == 1500


def test_garment_enum_values():
    assert Garment.TSHIRT.value == "tshirt"
    assert Garment.STICKER.value == "sticker"


def test_placement_enum_values():
    assert Placement.FRONT_CENTER.value == "front_center"
    assert Placement.LEFT_CHEST.value == "left_chest"
