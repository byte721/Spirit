/**
 * Mockup utility: given a Design and a garment template image URL,
 * returns the props needed to layer the design over the garment.
 *
 * Doesn't do compositing in the browser; that's handled server-side or
 * by the consuming app's canvas. This just provides the geometry hints
 * so consumers don't have to hardcode coordinates per garment.
 */
import type { Design, Garment, Placement } from "../types";

export interface MockupOverlay {
  garmentImageUrl: string;
  design: Design;
  topPct: number;
  leftPct: number;
  widthPct: number;
}

const PLACEMENT_GEOMETRY: Record<Placement, { topPct: number; leftPct: number; widthPct: number }> = {
  front_center: { topPct: 28, leftPct: 30, widthPct: 40 },
  front_pocket: { topPct: 30, leftPct: 60, widthPct: 12 },
  back_center: { topPct: 25, leftPct: 28, widthPct: 44 },
  left_chest: { topPct: 22, leftPct: 60, widthPct: 14 },
  sleeve: { topPct: 35, leftPct: 5, widthPct: 12 },
  hem: { topPct: 70, leftPct: 30, widthPct: 40 },
};

export function buildMockupOverlay(
  design: Design,
  garmentImageUrl: string,
  placement: Placement,
): MockupOverlay {
  const geom = PLACEMENT_GEOMETRY[placement];
  return {
    garmentImageUrl,
    design,
    ...geom,
  };
}

export function defaultMockupUrl(garment: Garment): string {
  return `/mockups/${garment}-default.png`;
}
