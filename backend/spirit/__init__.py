"""spirit: AI-powered merch design generator.

Turns text prompts into print-ready merchandise designs. Apparel-aware
prompt expansion, garment-aware bleed/safe-area constraints, deterministic
re-roll, and brand kit support.
"""
from spirit._version import __version__
from spirit.api.app import create_app
from spirit.generators.config import GenerationConfig
from spirit.generators.merch import MerchGenerator

__all__ = [
    "__version__",
    "create_app",
    "MerchGenerator",
    "GenerationConfig",
]
