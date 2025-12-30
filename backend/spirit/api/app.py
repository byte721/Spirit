"""FastAPI app for Spirit.

Exposes:
  POST /generate    create a new design
  GET  /design/:id  retrieve a saved design
  GET  /health      ping
"""
from __future__ import annotations

import base64
import logging
from typing import Any

from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field

from spirit._version import __version__
from spirit.generators.config import Garment, GenerationConfig, Placement
from spirit.generators.merch import MerchGenerator

log = logging.getLogger(__name__)


class GenerateRequest(BaseModel):
    prompt: str = Field(..., min_length=1, max_length=400)
    garment: Garment = Garment.TSHIRT
    placement: Placement = Placement.FRONT_CENTER
    palette_hex: list[str] = Field(default_factory=list)
    brand_kit_id: str | None = None
    seed: int | None = None
    style_strength: float = Field(default=0.7, ge=0.0, le=1.0)


class GenerateResponse(BaseModel):
    design_id: str
    image_b64: str
    mime_type: str
    width_px: int
    height_px: int
    seed_used: int | None
    notes: list[str]


def create_app(generator: MerchGenerator | None = None) -> FastAPI:
    """Build and return the FastAPI app."""
    app = FastAPI(
        title="spirit",
        description="AI merch design generator",
        version=__version__,
    )
    gen = generator or MerchGenerator()

    @app.get("/health")
    async def health() -> dict[str, Any]:
        return {"status": "ok", "version": __version__}

    @app.post("/generate", response_model=GenerateResponse)
    async def generate(req: GenerateRequest) -> GenerateResponse:
        config = GenerationConfig(
            garment=req.garment,
            placement=req.placement,
            palette_hex=req.palette_hex,
            brand_kit_id=req.brand_kit_id,
            seed=req.seed,
            style_strength=req.style_strength,
        )
        try:
            design = await gen.generate(req.prompt, config)
        except RuntimeError as exc:
            raise HTTPException(status_code=502, detail=str(exc)) from exc
        return GenerateResponse(
            design_id=design.id,
            image_b64=base64.b64encode(design.image_bytes).decode("ascii"),
            mime_type=design.mime_type,
            width_px=design.width_px,
            height_px=design.height_px,
            seed_used=design.seed_used,
            notes=design.notes,
        )

    return app






