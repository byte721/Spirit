/**
 * @spirit/sdk: React SDK for the Spirit AI merch design API.
 */
export { SpiritClient } from "./api/client";
export { useGenerate } from "./hooks/useGenerate";
export { DesignPreview } from "./components/DesignPreview";
export { buildMockupOverlay, defaultMockupUrl } from "./utils/mockup";
export type {
  Design,
  GenerateRequest,
  Garment,
  Placement,
  SpiritClientConfig,
} from "./types";

