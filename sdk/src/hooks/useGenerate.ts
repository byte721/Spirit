/**
 * useGenerate: React hook that wraps the SpiritClient.generate call.
 *
 * Tracks loading, error, and the most recent design. Designed to be used
 * inside a single component where the user types a prompt and clicks
 * generate.
 */
import { useCallback, useState } from "react";
import { SpiritClient } from "../api/client";
import type { Design, GenerateRequest } from "../types";

export interface UseGenerateState {
  loading: boolean;
  error: Error | null;
  design: Design | null;
  generate: (req: GenerateRequest) => Promise<Design | null>;
  reset: () => void;
}

export function useGenerate(client: SpiritClient): UseGenerateState {
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState<Error | null>(null);
  const [design, setDesign] = useState<Design | null>(null);

  const generate = useCallback(
    async (req: GenerateRequest): Promise<Design | null> => {
      setLoading(true);
      setError(null);
      try {
        const result = await client.generate(req);
        setDesign(result);
        return result;
      } catch (err) {
        const e = err instanceof Error ? err : new Error(String(err));
        setError(e);
        return null;
      } finally {
        setLoading(false);
      }
    },
    [client],
  );

  const reset = useCallback(() => {
    setError(null);
    setDesign(null);
  }, []);

  return { loading, error, design, generate, reset };
}

