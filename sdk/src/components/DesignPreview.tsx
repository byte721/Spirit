/**
 * DesignPreview: renders a Design as an img element with a few
 * presentation niceties.
 *
 * Falls back to an empty placeholder if no design is provided.
 */
import type { CSSProperties } from "react";
import type { Design } from "../types";

export interface DesignPreviewProps {
  design: Design | null;
  className?: string;
  style?: CSSProperties;
  alt?: string;
}

export function DesignPreview({ design, className, style, alt }: DesignPreviewProps) {
  if (!design) {
    return (
      <div
        className={className}
        style={{
          width: "100%",
          aspectRatio: "1",
          display: "flex",
          alignItems: "center",
          justifyContent: "center",
          color: "#888",
          ...style,
        }}
      >
        no design yet
      </div>
    );
  }

  const src = `data:${design.mimeType};base64,${design.imageB64}`;
  return (
    <img
      src={src}
      alt={alt ?? "generated design"}
      className={className}
      style={{ maxWidth: "100%", height: "auto", ...style }}
      width={design.widthPx}
      height={design.heightPx}
    />
  );
}
