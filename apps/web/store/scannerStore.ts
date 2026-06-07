"use client";
import { create } from "zustand";
import type { PatternDetection } from "@/types/scanner";
import { api } from "@/services/api";

type ScannerState = {
  detections: PatternDetection[];
  loading: boolean;
  error?: string;
  query: string;
  setQuery: (query: string) => void;
  load: () => Promise<void>;
};

export const useScannerStore = create<ScannerState>((set, get) => ({
  detections: [],
  loading: false,
  query: "market=NSE&universe=NIFTY50&timeframe=1D&min_confidence=60",
  setQuery: (query) => set({ query }),
  load: async () => {
    set({ loading: true, error: undefined });
    try {
      set({ detections: await api.liveScanner(get().query), loading: false });
    } catch (error) {
      set({ error: error instanceof Error ? error.message : "Scanner failed", loading: false });
    }
  },
}));
