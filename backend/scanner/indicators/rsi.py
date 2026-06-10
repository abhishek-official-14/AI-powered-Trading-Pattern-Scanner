import pandas as pd


def calculate_rsi(close: pd.Series, period: int = 14) -> pd.Series:
    if close is None or close.empty:
        return pd.Series(dtype=float)

    delta = close.diff()
    gain = delta.clip(lower=0)
    loss = -delta.clip(upper=0)

    avg_gain = gain.ewm(alpha=1 / period, min_periods=period, adjust=False).mean()
    avg_loss = loss.ewm(alpha=1 / period, min_periods=period, adjust=False).mean()

    rs = avg_gain / avg_loss.replace(0, pd.NA)
    rsi = 100 - (100 / (1 + rs))

    return rsi.fillna(50)


def rsi_signal(value: float | None) -> str:
    if value is None:
        return "NEUTRAL"
    if value >= 70:
        return "OVERBOUGHT"
    if value <= 30:
        return "OVERSOLD"
    return "NEUTRAL"