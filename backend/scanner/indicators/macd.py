import pandas as pd


def calculate_macd(
    close: pd.Series,
    fast: int = 12,
    slow: int = 26,
    signal: int = 9,
) -> pd.DataFrame:
    if close is None or close.empty:
        return pd.DataFrame(columns=["macd", "signal", "histogram"])

    ema_fast = close.ewm(span=fast, adjust=False).mean()
    ema_slow = close.ewm(span=slow, adjust=False).mean()
    macd_line = ema_fast - ema_slow
    signal_line = macd_line.ewm(span=signal, adjust=False).mean()
    histogram = macd_line - signal_line

    return pd.DataFrame(
        {
            "macd": macd_line,
            "signal": signal_line,
            "histogram": histogram,
        }
    )


def macd_signal_label(macd_df: pd.DataFrame) -> str:
    if macd_df is None or macd_df.empty or len(macd_df) < 2:
        return "NEUTRAL"

    last = macd_df.iloc[-1]
    prev = macd_df.iloc[-2]

    bullish_cross = prev["macd"] <= prev["signal"] and last["macd"] > last["signal"]
    bearish_cross = prev["macd"] >= prev["signal"] and last["macd"] < last["signal"]

    if bullish_cross:
        return "BULLISH_CROSSOVER"
    if bearish_cross:
        return "BEARISH_CROSSOVER"
    if last["macd"] > last["signal"]:
        return "BULLISH"
    if last["macd"] < last["signal"]:
        return "BEARISH"
    return "NEUTRAL"

def macd_strength(macd_df: pd.DataFrame) -> float:
    if macd_df is None or len(macd_df) < 3:
        return 0.5

    hist = macd_df["histogram"]

    current = float(hist.iloc[-1])
    previous = float(hist.iloc[-2])

    if current > 0 and current > previous:
        return 1.0

    if current > 0:
        return 0.8

    if current < 0 and current < previous:
        return 0.2

    return 0.5