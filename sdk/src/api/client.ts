/**
 * SpiritClient: the primary entry point for the SDK.
 *
 * Wraps the Spirit backend's HTTP API. Keeps the React layer thin: hooks
 * and components import this client rather than calling fetch directly.
 */
import type {
  Design,
  GenerateRequest,
  SpiritClientConfig,
} from "../types";

interface ApiGenerateResponse {
  design_id: string;
  image_b64: string;
  mime_type: string;
  width_px: number;
  height_px: number;
  seed_used: number | null;
  notes: string[];
}

export class SpiritClient {
  private baseUrl: string;
  private apiKey?: string;
  private fetchImpl: typeof fetch;

  constructor(config: SpiritClientConfig) {
    this.baseUrl = config.baseUrl.replace(/\/$/, "");
    this.apiKey = config.apiKey;
    this.fetchImpl = config.fetchImpl ?? fetch;
  }

  private headers(): Record<string, string> {
    const headers: Record<string, string> = {
      "Content-Type": "application/json",
    };
    if (this.apiKey) {
      headers["Authorization"] = `Bearer ${this.apiKey}`;
    }
    return headers;
  }

  async health(): Promise<{ status: string; version: string }> {
    const res = await this.fetchImpl(`${this.baseUrl}/health`, {
      method: "GET",
      headers: this.headers(),
    });
    if (!res.ok) {
      throw new Error(`spirit health check failed: ${res.status}`);
    }
    return res.json();
  }

  async generate(req: GenerateRequest): Promise<Design> {
    const body = {
      prompt: req.prompt,
      garment: req.garment,
      placement: req.placement,
      palette_hex: req.paletteHex,
      brand_kit_id: req.brandKitId,
      seed: req.seed,
      style_strength: req.styleStrength,
    };

    const res = await this.fetchImpl(`${this.baseUrl}/generate`, {
      method: "POST",
      headers: this.headers(),
      body: JSON.stringify(body),
    });

    if (!res.ok) {
      const text = await res.text();
      throw new Error(`spirit generate failed (${res.status}): ${text}`);
    }

    const data: ApiGenerateResponse = await res.json();
    return {
      designId: data.design_id,
      imageB64: data.image_b64,
      mimeType: data.mime_type,
      widthPx: data.width_px,
      heightPx: data.height_px,
      seedUsed: data.seed_used,
      notes: data.notes,
    };
  }
}



