import pandas as pd


def ema(series: pd.Series, period: int) -> pd.Series:
    if series is None or series.empty:
        return pd.Series(dtype=float)
    return series.ewm(span=period, adjust=False).mean()


def trend_label(data: pd.DataFrame) -> str:
    if data is None or data.empty or "close" not in data.columns:
        return "SIDEWAYS"

    close = data["close"]
    ema20 = ema(close, 20)
    ema50 = ema(close, 50)
    ema200 = ema(close, 200)

    if len(close) < 200:
        return "SIDEWAYS"

    c = float(close.iloc[-1])
    e20 = float(ema20.iloc[-1])
    e50 = float(ema50.iloc[-1])
    e200 = float(ema200.iloc[-1])

    if c > e20 > e50 > e200:
        return "STRONG_UPTREND"
    if e20 > e50 > e200:
        return "UPTREND"
    if c < e20 < e50 < e200:
        return "STRONG_DOWNTREND"
    if e20 < e50 < e200:
        return "DOWNTREND"
    return "SIDEWAYS"