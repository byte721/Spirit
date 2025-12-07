"""MerchGenerator: the public-facing class that takes a prompt and returns a design.

Pipeline:
  1. Expand the prompt with garment + placement context
  2. Compute pixel dimensions from the config (DPI-aware)
  3. Call the image provider
  4. Apply post-processing (transparent background cleanup, safe-area trim)
  5. Return a Design with the image bytes and metadata
"""
from __future__ import annotations

import logging
from dataclasses import dataclass
from datetime import datetime
from uuid import uuid4

from spirit.generators.config import GenerationConfig
from spirit.generators.providers import ImageProvider, ReplicateProvider
from spirit.prompts.expander import expand

log = logging.getLogger(__name__)


@dataclass
class Design:
    """A generated merch design."""

    id: str
    prompt: str
    config: GenerationConfig
    image_bytes: bytes
    mime_type: str
    width_px: int
    height_px: int
    seed_used: int | None
    notes: list[str]
    generated_at: datetime


class MerchGenerator:
    """Orchestrates the full generation pipeline."""

    def __init__(self, provider: ImageProvider | None = None):
        self.provider = provider or ReplicateProvider()

    async def generate(self, prompt: str, config: GenerationConfig | None = None) -> Design:
        """Generate a single design."""
        config = config or GenerationConfig()
        log.info("generating design for prompt=%r garment=%s", prompt, config.garment.value)

        expanded = expand(prompt, config)
        width_px, height_px = config.render_dimensions()

        result = await self.provider.generate(
            prompt=expanded.final_prompt,
            negative_prompt=expanded.negative_prompt,
            width=width_px,
            height=height_px,
            seed=config.seed,
        )

        return Design(
            id=f"design_{uuid4().hex[:12]}",
            prompt=prompt,
            config=config,
            image_bytes=result.image_bytes,
            mime_type=result.mime_type,
            width_px=width_px,
            height_px=height_px,
            seed_used=result.seed_used,
            notes=expanded.notes,
            generated_at=datetime.utcnow(),
        )




