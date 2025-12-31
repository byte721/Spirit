"""Tests for the FastAPI app."""
from __future__ import annotations

import base64
from datetime import datetime
from unittest.mock import AsyncMock

from fastapi.testclient import TestClient

from spirit.api.app import create_app
from spirit.generators.config import GenerationConfig
from spirit.generators.merch import Design, MerchGenerator


def _stub_generator(image_bytes: bytes = b"PNGDATA") -> MerchGenerator:
    gen = MerchGenerator.__new__(MerchGenerator)
    gen.provider = None
    design = Design(
        id="design_test",
        prompt="test",
        config=GenerationConfig(),
        image_bytes=image_bytes,
        mime_type="image/png",
        width_px=3600,
        height_px=4200,
        seed_used=42,
        notes=["note"],
        generated_at=datetime.utcnow(),
    )
    gen.generate = AsyncMock(return_value=design)
    return gen


def test_health_endpoint():
    client = TestClient(create_app(generator=_stub_generator()))
    r = client.get("/health")
    assert r.status_code == 200
    assert r.json()["status"] == "ok"


def test_generate_endpoint_returns_b64():
    gen = _stub_generator(b"\x89PNG\r\n\x1a\n")
    client = TestClient(create_app(generator=gen))
    r = client.post("/generate", json={"prompt": "cool dragon"})
    assert r.status_code == 200
    body = r.json()
    assert body["design_id"] == "design_test"
    assert base64.b64decode(body["image_b64"]) == b"\x89PNG\r\n\x1a\n"


def test_generate_endpoint_propagates_provider_error():
    gen = MerchGenerator.__new__(MerchGenerator)
    gen.provider = None
    gen.generate = AsyncMock(side_effect=RuntimeError("provider down"))
    client = TestClient(create_app(generator=gen))
    r = client.post("/generate", json={"prompt": "test"})
    assert r.status_code == 502
    assert "provider down" in r.json()["detail"]


def test_generate_rejects_empty_prompt():
    client = TestClient(create_app(generator=_stub_generator()))
    r = client.post("/generate", json={"prompt": ""})
    assert r.status_code == 422

