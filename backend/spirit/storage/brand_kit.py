"""BrandKit: locks designs to a brand's colors, fonts, and style references.

Stored as JSON. A brand kit can be referenced by id from a GenerationConfig
and Spirit will inject the kit's color palette and style hints into the
prompt expansion stage.
"""
from __future__ import annotations

import json
from dataclasses import dataclass, field
from pathlib import Path


@dataclass
class BrandKit:
    """Locked brand styling for a single project or company."""

    id: str
    name: str
    palette_hex: list[str] = field(default_factory=list)
    style_keywords: list[str] = field(default_factory=list)
    forbidden_keywords: list[str] = field(default_factory=list)
    notes: str = ""

    def to_json(self) -> str:
        return json.dumps(self.__dict__, indent=2)

    @classmethod
    def from_json(cls, raw: str) -> BrandKit:
        return cls(**json.loads(raw))


class BrandKitStore:
    """File-based brand kit store."""

    def __init__(self, root: Path | str = "brand_kits"):
        self.root = Path(root)
        self.root.mkdir(parents=True, exist_ok=True)

    def save(self, kit: BrandKit) -> Path:
        path = self.root / f"{kit.id}.json"
        path.write_text(kit.to_json())
        return path

    def load(self, kit_id: str) -> BrandKit:
        path = self.root / f"{kit_id}.json"
        if not path.exists():
            raise FileNotFoundError(f"brand kit not found: {kit_id}")
        return BrandKit.from_json(path.read_text())

    def list_all(self) -> list[str]:
        return sorted(p.stem for p in self.root.glob("*.json"))




