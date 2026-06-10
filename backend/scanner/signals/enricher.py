# import pandas as pd

# from backend.models.schemas import PatternDetection
# from backend.scanner.indicators.ema import trend_label
# from backend.scanner.indicators.macd import calculate_macd, macd_signal_label
# from backend.scanner.indicators.rsi import calculate_rsi, rsi_signal
# from backend.scanner.indicators.volume import volume_profile
# from backend.scanner.signals.entry_exit import build_trade_levels
# from backend.scanner.signals.signal_generator import generate_signal


# def enrich_detection(data: pd.DataFrame, detection: PatternDetection) -> PatternDetection:
#     if data is None or data.empty:
#         return detection

#     close = data["close"] if "close" in data.columns else None

#     rsi_value = None
#     macd_sig = "NEUTRAL"
#     trend = "SIDEWAYS"
#     volume_strength = "LOW"
#     volume_change_percent = 0.0

#     if close is not None and not close.empty:
#         rsi_series = calculate_rsi(close)
#         if not rsi_series.empty:
#             rsi_value = float(rsi_series.iloc[-1])

#         macd_df = calculate_macd(close)
#         macd_sig = macd_signal_label(macd_df)

#     trend = trend_label(data)
#     volume_strength, volume_change_percent = volume_profile(data)

#     levels = build_trade_levels(
#         data=data,
#         direction=detection.direction,
#         support=detection.support,
#         resistance=detection.resistance,
#         breakout=detection.breakout,
#     )

#     signals = generate_signal(
#         detection=detection,
#         trend=trend,
#         rsi_value=rsi_value,
#         macd_signal=macd_sig,
#         volume_strength=volume_strength,
#         volume_change_percent=volume_change_percent,
#     )

#     updates = {
#         "rsi": round(rsi_value, 2) if rsi_value is not None else None,
#         **levels,
#         **signals,
#     }

#     for key, value in updates.items():
#         setattr(detection, key, value)

#     return detection



















import pandas as pd

from backend.models.schemas import PatternDetection
from backend.scanner.indicators.ema import trend_label
from backend.scanner.indicators.macd import calculate_macd, macd_signal_label
from backend.scanner.indicators.rsi import calculate_rsi, rsi_signal
from backend.scanner.indicators.volume import volume_profile
from backend.scanner.signals.entry_exit import build_trade_levels
from backend.scanner.signals.signal_generator import generate_signal

def enrich_detection(
    data: pd.DataFrame,
    detection: PatternDetection,
) -> PatternDetection:

    if data is None or data.empty:
        return detection

    close = data["close"] if "close" in data.columns else None

    rsi_value = None
    macd_sig = "NEUTRAL"
    trend = "SIDEWAYS"
    volume_strength = "LOW"
    volume_change_percent = 0.0

    try:
        if close is not None and not close.empty:

            rsi_series = calculate_rsi(close)

            if not rsi_series.empty:
                rsi_value = float(rsi_series.iloc[-1])

            macd_df = calculate_macd(close)
            macd_sig = macd_signal_label(macd_df)

    except Exception as e:
        print(f"RSI/MACD Error: {e}")

    try:
        trend = trend_label(data)
    except Exception as e:
        print(f"Trend Error: {e}")

    try:
        volume_strength, volume_change_percent = volume_profile(data)
    except Exception as e:
        print(f"Volume Error: {e}")

    try:
        levels = build_trade_levels(
            data=data,
            direction=detection.direction,
            support=detection.support,
            resistance=detection.resistance,
            breakout=detection.breakout,
        )
    except Exception as e:
        print(f"Trade Level Error: {e}")

        levels = {
            "entry": None,
            "stoploss": None,
            "target1": None,
            "target2": None,
            "risk_reward": None,
        }

    try:
        signals = generate_signal(
            detection=detection,
            trend=trend,
            rsi_value=rsi_value,
            macd_signal=macd_sig,
            volume_strength=volume_strength,
            volume_change_percent=volume_change_percent,
        )
    except Exception as e:
        print(f"Signal Error: {e}")

        signals = {
            "signal": "NEUTRAL",
            "signal_strength": "LOW",
            "probability": detection.confidence,
            "final_score": detection.confidence,
        }

    updates = {
        "rsi": round(rsi_value, 2) if rsi_value is not None else None,
        **levels,
        **signals,
    }

    model_fields = set(detection.model_fields.keys())

    for key, value in updates.items():
        if key in model_fields:
            setattr(detection, key, value)

    return detection