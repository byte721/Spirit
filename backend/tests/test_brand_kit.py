"""Tests for BrandKit and BrandKitStore."""
from __future__ import annotations

import tempfile

import pytest

from spirit.storage.brand_kit import BrandKit, BrandKitStore


def test_brand_kit_serialization_roundtrip():
    kit = BrandKit(
        id="bk_acme",
        name="ACME Co.",
        palette_hex=["#000000", "#ffffff"],
        style_keywords=["minimalist", "geometric"],
    )
    raw = kit.to_json()
    restored = BrandKit.from_json(raw)
    assert restored.id == "bk_acme"
    assert restored.palette_hex == ["#000000", "#ffffff"]


def test_brand_kit_store_save_load():
    with tempfile.TemporaryDirectory() as tmp:
        store = BrandKitStore(root=tmp)
        kit = BrandKit(id="bk_test", name="Test")
        store.save(kit)
        loaded = store.load("bk_test")
        assert loaded.name == "Test"


def test_brand_kit_store_missing_raises():
    with tempfile.TemporaryDirectory() as tmp:
        store = BrandKitStore(root=tmp)
        with pytest.raises(FileNotFoundError):
            store.load("nope")


def test_brand_kit_store_list_all():
    with tempfile.TemporaryDirectory() as tmp:
        store = BrandKitStore(root=tmp)
        store.save(BrandKit(id="a", name="a"))
        store.save(BrandKit(id="b", name="b"))
        all_ids = store.list_all()
        assert all_ids == ["a", "b"]

