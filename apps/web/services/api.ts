import type { PatternDetection } from "@/types/scanner";

const API_URL = process.env.NEXT_PUBLIC_API_URL ?? "http://localhost:8000/api";

async function request<T>(path: string, init?: RequestInit): Promise<T> {
  const response = await fetch(`${API_URL}${path}`, { ...init, headers: { "Content-Type": "application/json", ...(init?.headers ?? {}) } });
  if (!response.ok) throw new Error(`API ${response.status}: ${await response.text()}`);
  return response.json() as Promise<T>;
}

export const api = {
  liveScanner: (query = "market=NSE&universe=NIFTY50&timeframe=1D&min_confidence=60") => request<PatternDetection[]>(`/scanner/live?${query}`),
  history: () => request<PatternDetection[]>("/scanner/history"),
  patterns: () => request<Array<{ id: number; name: string; category: string; description: string }>>("/patterns"),
  createWatchlist: (payload: { name: string; symbols: string[] }) => request("/watchlists", { method: "POST", body: JSON.stringify(payload) }),
  createAlert: (payload: { symbol?: string; pattern?: string; min_confidence: number; channels: string[] }) => request("/alerts", { method: "POST", body: JSON.stringify(payload) }),
};
