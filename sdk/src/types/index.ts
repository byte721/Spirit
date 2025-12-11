/**
 * Core types for the Spirit SDK.
 *
 * These mirror the backend's GenerationConfig and GenerateResponse so the
 * SDK and API stay in sync. Update both in lockstep.
 */

export type Garment =
  | "tshirt"
  | "hoodie"
  | "longsleeve"
  | "crewneck"
  | "tank"
  | "cap"
  | "tote"
  | "sticker";

export type Placement =
  | "front_center"
  | "front_pocket"
  | "back_center"
  | "left_chest"
  | "sleeve"
  | "hem";

export interface GenerateRequest {
  prompt: string;
  garment?: Garment;
  placement?: Placement;
  paletteHex?: string[];
  brandKitId?: string;
  seed?: number;
  styleStrength?: number;
}

export interface Design {
  designId: string;
  imageB64: string;
  mimeType: string;
  widthPx: number;
  heightPx: number;
  seedUsed: number | null;
  notes: string[];
}

export interface SpiritClientConfig {
  baseUrl: string;
  apiKey?: string;
  fetchImpl?: typeof fetch;
}
