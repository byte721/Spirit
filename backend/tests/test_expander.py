"""Tests for prompt expansion."""
from __future__ import annotations

from spirit.generators.config import Garment, GenerationConfig
from spirit.prompts.expander import expand


def test_expand_basic_tshirt():
    config = GenerationConfig()
    result = expand("cool dragon", config)
    assert "screen-printed t-shirt graphic" in result.final_prompt
    assert "centered composition" in result.final_prompt
    assert "transparent background" in result.final_prompt


def test_expand_cap_uses_embroidered_context():
    config = GenerationConfig(garment=Garment.CAP)
    result = expand("logo", config)
    assert "embroidered cap design" in result.final_prompt


def test_expand_with_palette_locks_colors():
    config = GenerationConfig(palette_hex=["#000000", "#ffffff", "#ff0000"])
    result = expand("racing flag", config)
    assert "#000000" in result.final_prompt
    assert any("locked to 3 colors" in n for n in result.notes)


def test_expand_brand_kit_in_notes():
    config = GenerationConfig(brand_kit_id="bk_acme")
    result = expand("logo", config)
    assert any("bk_acme" in n for n in result.notes)


def test_expand_negative_prompt_includes_print_blockers():
    config = GenerationConfig()
    result = expand("anything", config)
    assert "photorealistic" in result.negative_prompt
    assert "watermark" in result.negative_prompt

