/**
 * Tests for SpiritClient using a mocked fetch.
 */
import { describe, expect, it, vi } from "vitest";
import { SpiritClient } from "../src/api/client";

function mockFetch(response: object, status = 200): typeof fetch {
  return vi.fn(async () => ({
    ok: status >= 200 && status < 300,
    status,
    json: async () => response,
    text: async () => JSON.stringify(response),
  })) as unknown as typeof fetch;
}

describe("SpiritClient", () => {
  it("hits the health endpoint", async () => {
    const fetchImpl = mockFetch({ status: "ok", version: "0.5.2" });
    const client = new SpiritClient({ baseUrl: "http://localhost:8000", fetchImpl });
    const result = await client.health();
    expect(result.status).toBe("ok");
  });

  it("maps snake_case API response to camelCase Design", async () => {
    const apiResponse = {
      design_id: "design_abc",
      image_b64: "AAA",
      mime_type: "image/png",
      width_px: 3600,
      height_px: 4200,
      seed_used: 42,
      notes: ["one"],
    };
    const fetchImpl = mockFetch(apiResponse);
    const client = new SpiritClient({ baseUrl: "http://localhost:8000", fetchImpl });
    const design = await client.generate({ prompt: "test" });
    expect(design.designId).toBe("design_abc");
    expect(design.imageB64).toBe("AAA");
    expect(design.widthPx).toBe(3600);
  });

  it("throws on non-2xx response", async () => {
    const fetchImpl = mockFetch({ detail: "boom" }, 502);
    const client = new SpiritClient({ baseUrl: "http://localhost:8000", fetchImpl });
    await expect(client.generate({ prompt: "test" })).rejects.toThrow(/spirit generate failed/);
  });

  it("strips trailing slash from baseUrl", async () => {
    const fetchImpl = vi.fn(async () => ({
      ok: true,
      status: 200,
      json: async () => ({ status: "ok", version: "0.5.2" }),
    })) as unknown as typeof fetch;
    const client = new SpiritClient({ baseUrl: "http://localhost:8000/", fetchImpl });
    await client.health();
    expect(fetchImpl).toHaveBeenCalledWith(
      "http://localhost:8000/health",
      expect.any(Object),
    );
  });
});
