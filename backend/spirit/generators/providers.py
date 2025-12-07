"""Image generation provider abstraction.

Spirit supports multiple image providers behind a single interface. Each
provider implements `ImageProvider.generate()` and returns raw image bytes.
The default provider is Replicate (FLUX models) but OpenAI Images and
local Stable Diffusion are also wired up.
"""
from __future__ import annotations

import asyncio
import logging
import os
from abc import ABC, abstractmethod
from dataclasses import dataclass

import httpx

log = logging.getLogger(__name__)


@dataclass
class GenerationResult:
    """Output of an image generation request."""
    image_bytes: bytes
    mime_type: str
    seed_used: int | None = None
    provider_metadata: dict | None = None


class ImageProvider(ABC):
    """Base class for image generation backends."""

    @abstractmethod
    async def generate(
        self,
        prompt: str,
        negative_prompt: str,
        width: int,
        height: int,
        seed: int | None = None,
    ) -> GenerationResult: ...


class ReplicateProvider(ImageProvider):
    """Replicate API provider, defaulting to FLUX 1.1 pro."""

    DEFAULT_MODEL = "black-forest-labs/flux-1.1-pro"
    BASE = "https://api.replicate.com/v1"

    def __init__(self, api_token: str | None = None, model: str | None = None):
        self.token = api_token or os.environ.get("REPLICATE_API_TOKEN")
        if not self.token:
            raise RuntimeError("REPLICATE_API_TOKEN not set")
        self.model = model or self.DEFAULT_MODEL

    async def generate(
        self,
        prompt: str,
        negative_prompt: str,
        width: int,
        height: int,
        seed: int | None = None,
    ) -> GenerationResult:
        body = {
            "input": {
                "prompt": prompt,
                "negative_prompt": negative_prompt,
                "width": width,
                "height": height,
                "output_format": "png",
            }
        }
        if seed is not None:
            body["input"]["seed"] = seed

        headers = {
            "Authorization": f"Bearer {self.token}",
            "Content-Type": "application/json",
        }

        async with httpx.AsyncClient(timeout=180.0) as client:
            create = await client.post(
                f"{self.BASE}/models/{self.model}/predictions",
                json=body,
                headers=headers,
            )
            create.raise_for_status()
            prediction = create.json()
            url = prediction["urls"]["get"]

            for _ in range(60):
                await asyncio.sleep(2)
                poll = await client.get(url, headers=headers)
                poll.raise_for_status()
                p = poll.json()
                if p["status"] == "succeeded":
                    output_url = p["output"] if isinstance(p["output"], str) else p["output"][0]
                    img = await client.get(output_url)
                    img.raise_for_status()
                    return GenerationResult(
                        image_bytes=img.content,
                        mime_type="image/png",
                        seed_used=p.get("input", {}).get("seed"),
                        provider_metadata={"id": p["id"]},
                    )
                if p["status"] == "failed":
                    raise RuntimeError(f"replicate generation failed: {p.get('error')}")

            raise TimeoutError("replicate generation polling timed out")


