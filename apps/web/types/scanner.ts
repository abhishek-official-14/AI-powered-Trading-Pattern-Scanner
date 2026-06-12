// export type PatternDetection = {
//   pattern: string;
//   symbol: string;
//   confidence: number;
//   breakout: boolean;
//   timeframe: string;
//   volume_confirmation: boolean;
//   screenshot_url?: string | null;
//   detected_at: string;
//   support?: number | null;
//   resistance?: number | null;
//   direction: "bullish" | "bearish" | "neutral";
// };

// export type ScannerStats = {
//   totalScans: number;
//   activePatterns: number;
//   breakoutsToday: number;
//   highConfidence: number;
// };

















// export type PatternDetection = {
//   pattern: string;
//   symbol: string;

//   confidence: number;
//   final_score: number;

//   breakout: boolean;
//   timeframe: string;

//   volume_confirmation: boolean;
//   screenshot_url?: string | null;

//   detected_at: string;

//   support?: number | null;
//   resistance?: number | null;

//   direction: "bullish" | "bearish" | "neutral";

//   signal: string;
//   signal_strength: string;
//   probability: number;

//   entry?: number | null;
//   stoploss?: number | null;

//   target1?: number | null;
//   target2?: number | null;

//   risk_reward?: number | null;

//   trend?: string;

//   rsi?: number | null;
//   rsi_signal?: string | null;

//   macd_signal?: string | null;

//   volume_strength?: string | null;
//   volume_change_percent?: number | null;
// };

// export type ScannerStats = {
//   totalScans: number;
//   activePatterns: number;
//   breakoutsToday: number;
//   highConfidence: number;
// };













export type PatternDetection = {
  pattern: string;
  symbol: string;

  confidence: number;
  final_score: number;

  breakout: boolean;
  timeframe: string;

  volume_confirmation: boolean;
  screenshot_url?: string | null;

  detected_at: string;

  support?: number | null;
  resistance?: number | null;

  direction: "bullish" | "bearish" | "neutral";

  signal: string;
  signal_strength: string;
  probability: number;

  entry?: number | null;
  stoploss?: number | null;

  target1?: number | null;
  target2?: number | null;

  risk_reward?: number | null;

  trend?: string;

  // Multi Timeframe Analysis
  mtf_alignment?: string;
  trend_1h?: string;
  trend_4h?: string;
  trend_1d?: string;

  // RSI
  rsi?: number | null;
  rsi_signal?: string | null;

  // MACD
  macd_signal?: string | null;

  // Volume
  volume_strength?: string | null;
  volume_change_percent?: number | null;
};

export type ScannerStats = {
  totalScans: number;
  activePatterns: number;
  breakoutsToday: number;
  highConfidence: number;
};