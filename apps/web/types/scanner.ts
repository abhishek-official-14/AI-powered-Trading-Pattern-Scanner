export type PatternDetection = {
  pattern: string;
  symbol: string;
  confidence: number;
  breakout: boolean;
  timeframe: string;
  volume_confirmation: boolean;
  screenshot_url?: string | null;
  detected_at: string;
  support?: number | null;
  resistance?: number | null;
  direction: "bullish" | "bearish" | "neutral";
};

export type ScannerStats = {
  totalScans: number;
  activePatterns: number;
  breakoutsToday: number;
  highConfidence: number;
};
