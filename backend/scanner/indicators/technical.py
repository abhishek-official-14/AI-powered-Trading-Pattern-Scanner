import numpy as np
import pandas as pd


def normalize_ohlcv(data: pd.DataFrame) -> pd.DataFrame:
    frame = data.copy()
    if isinstance(frame.columns, pd.MultiIndex):
        frame.columns = [c[0].lower() for c in frame.columns]
    frame.columns = [str(c).lower() for c in frame.columns]
    required = {"open", "high", "low", "close", "volume"}
    missing = required.difference(frame.columns)
    if missing:
        raise ValueError(f"OHLCV data missing required columns: {sorted(missing)}")
    return frame.dropna(subset=list(required)).tail(260)


def atr(data: pd.DataFrame, period: int = 14) -> pd.Series:
    high_low = data["high"] - data["low"]
    high_close = (data["high"] - data["close"].shift()).abs()
    low_close = (data["low"] - data["close"].shift()).abs()
    ranges = pd.concat([high_low, high_close, low_close], axis=1).max(axis=1)
    return ranges.rolling(period).mean().bfill()


def volume_spike(data: pd.DataFrame, window: int = 20, multiplier: float = 1.25) -> bool:
    if len(data) < window + 1:
        return False
    avg_volume = data["volume"].tail(window + 1).iloc[:-1].mean()
    return bool(data["volume"].iloc[-1] > avg_volume * multiplier)


def trend_slope(series: pd.Series, window: int = 40) -> float:
    values = series.dropna().tail(window).to_numpy(dtype=float)
    if len(values) < 3:
        return 0.0
    x = np.arange(len(values))
    return float(np.polyfit(x, values, 1)[0] / max(np.mean(values), 1e-9))


def pivot_points(data: pd.DataFrame, order: int = 3) -> tuple[list[tuple[int, float]], list[tuple[int, float]]]:
    highs: list[tuple[int, float]] = []
    lows: list[tuple[int, float]] = []
    high = data["high"].to_numpy(dtype=float)
    low = data["low"].to_numpy(dtype=float)
    for idx in range(order, len(data) - order):
        if high[idx] == high[idx - order : idx + order + 1].max():
            highs.append((idx, float(high[idx])))
        if low[idx] == low[idx - order : idx + order + 1].min():
            lows.append((idx, float(low[idx])))
    return highs, lows


def near(a: float, b: float, tolerance: float) -> bool:
    return abs(a - b) <= tolerance * max(abs(a), abs(b), 1e-9)


def line_slope(points: list[tuple[int, float]]) -> float:
    if len(points) < 2:
        return 0.0
    x = np.array([p[0] for p in points], dtype=float)
    y = np.array([p[1] for p in points], dtype=float)
    return float(np.polyfit(x, y, 1)[0] / max(np.mean(y), 1e-9))
