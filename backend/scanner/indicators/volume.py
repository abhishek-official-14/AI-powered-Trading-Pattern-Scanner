import pandas as pd


def volume_profile(
    data: pd.DataFrame,
    window: int = 20,
) -> tuple[str, float]:
    if data is None or data.empty or "volume" not in data.columns:
        return "LOW", 0.0

    if len(data) < window + 1:
        return "LOW", 0.0

    recent = data["volume"].tail(window + 1)
    avg_volume = float(recent.iloc[:-1].mean())
    last_volume = float(recent.iloc[-1])

    if avg_volume <= 0:
        return "LOW", 0.0

    change_percent = ((last_volume - avg_volume) / avg_volume) * 100

    if change_percent >= 75:
        strength = "STRONG"
    elif change_percent >= 25:
        strength = "ABOVE_AVG"
    elif change_percent <= -25:
        strength = "LOW"
    else:
        strength = "NORMAL"

    return strength, round(change_percent, 2)