# import pandas as pd

# from backend.scanner.indicators.technical import atr


# def build_trade_levels(
#     data: pd.DataFrame,
#     direction: str,
#     support: float | None = None,
#     resistance: float | None = None,
#     breakout: bool = False,
# ) -> dict[str, float | None]:
#     if data is None or data.empty or "close" not in data.columns:
#         return {
#             "entry": None,
#             "stoploss": None,
#             "target1": None,
#             "target2": None,
#             "risk_reward": None,
#         }

#     close = float(data["close"].iloc[-1])
#     atr_value = float(atr(data).iloc[-1]) if len(data) else 0.0
#     atr_buffer = max(atr_value * 1.2, close * 0.01)

#     bullish = direction.lower() == "bullish"

#     if bullish:
#         entry = float(resistance) if breakout and resistance is not None else close
#         stoploss = float(support) if support is not None else entry - atr_buffer
#         risk = max(entry - stoploss, close * 0.005)
#         target1 = entry + (risk * 1.5)
#         target2 = entry + (risk * 2.5)
#     else:
#         entry = float(support) if breakout and support is not None else close
#         stoploss = float(resistance) if resistance is not None else entry + atr_buffer
#         risk = max(stoploss - entry, close * 0.005)
#         target1 = entry - (risk * 1.5)
#         target2 = entry - (risk * 2.5)

#     rr = None
#     try:
#         rr = round(abs((target1 - entry) / (entry - stoploss)), 2) if (entry - stoploss) != 0 else None
#     except Exception:
#         rr = None

#     return {
#         "entry": round(entry, 2),
#         "stoploss": round(stoploss, 2),
#         "target1": round(target1, 2),
#         "target2": round(target2, 2),
#         "risk_reward": rr,
#     }














import pandas as pd

from backend.scanner.indicators.technical import atr


def build_trade_levels(
    data: pd.DataFrame,
    direction: str,
    support: float | None = None,
    resistance: float | None = None,
    breakout: bool = False,
) -> dict[str, float | None]:

    if data is None or data.empty or "close" not in data.columns:
        return {
            "entry": None,
            "stoploss": None,
            "target1": None,
            "target2": None,
            "risk_reward": None,
        }

    close = float(data["close"].iloc[-1])

    try:
        atr_value = float(atr(data).iloc[-1])
    except Exception:
        atr_value = 0.0

    atr_buffer = max(
        atr_value * 1.2,
        close * 0.01,
    )

    direction = (direction or "neutral").lower()

    # -------------------------
    # Bullish Setup
    # -------------------------
    if direction == "bullish":

        entry = (
            float(resistance)
            if breakout and resistance is not None
            else close
        )

        stoploss = (
            float(support)
            if support is not None
            else entry - atr_buffer
        )

        risk = max(
            entry - stoploss,
            close * 0.005,
        )

        target1 = entry + risk * 1.5
        target2 = entry + risk * 2.5

    # -------------------------
    # Bearish Setup
    # -------------------------
    elif direction == "bearish":

        entry = (
            float(support)
            if breakout and support is not None
            else close
        )

        stoploss = (
            float(resistance)
            if resistance is not None
            else entry + atr_buffer
        )

        risk = max(
            stoploss - entry,
            close * 0.005,
        )

        target1 = entry - risk * 1.5
        target2 = entry - risk * 2.5

    # -------------------------
    # Neutral Setup
    # -------------------------
    else:

        entry = close
        stoploss = close - atr_buffer

        risk = max(
            entry - stoploss,
            close * 0.005,
        )

        target1 = entry + risk
        target2 = entry + risk * 2

    rr = None

    try:
        risk_distance = abs(entry - stoploss)
        reward_distance = abs(target1 - entry)

        if risk_distance > 0:
            rr = round(
                reward_distance / risk_distance,
                2,
            )
    except Exception:
        rr = None

    return {
        "entry": round(entry, 2),
        "stoploss": round(stoploss, 2),
        "target1": round(target1, 2),
        "target2": round(target2, 2),
        "risk_reward": rr,
    }