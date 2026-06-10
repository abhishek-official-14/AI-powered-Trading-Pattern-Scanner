# from backend.models.schemas import PatternDetection
# from backend.scanner.indicators.ema import trend_label
# from backend.scanner.indicators.macd import macd_signal_label
# from backend.scanner.indicators.rsi import rsi_signal


# def _clamp(value: float, low: float = 0.0, high: float = 100.0) -> float:
#     return max(low, min(high, value))


# def generate_signal(
#     detection: PatternDetection,
#     trend: str,
#     rsi_value: float | None,
#     macd_signal: str,
#     volume_strength: str,
#     volume_change_percent: float,
# ) -> dict[str, float | str]:
#     direction = (detection.direction or "neutral").lower()
#     score = float(detection.confidence)

#     if detection.breakout:
#         score += 8
#     if direction == "bullish":
#         score += 6
#     elif direction == "bearish":
#         score += 6

#     if trend in {"STRONG_UPTREND", "UPTREND"} and direction == "bullish":
#         score += 10
#     if trend in {"STRONG_DOWNTREND", "DOWNTREND"} and direction == "bearish":
#         score += 10

#     if macd_signal in {"BULLISH_CROSSOVER", "BULLISH"} and direction == "bullish":
#         score += 8
#     if macd_signal in {"BEARISH_CROSSOVER", "BEARISH"} and direction == "bearish":
#         score += 8

#     if volume_strength == "STRONG":
#         score += 5
#     elif volume_strength == "ABOVE_AVG":
#         score += 3

#     if rsi_value is not None:
#         if direction == "bullish" and rsi_value <= 70:
#             score += 4
#         if direction == "bearish" and rsi_value >= 30:
#             score += 4
#         if direction == "bullish" and rsi_value <= 35:
#             score += 3
#         if direction == "bearish" and rsi_value >= 65:
#             score += 3

#     score = _clamp(score)

#     if direction == "bullish":
#         if score >= 85:
#             signal = "STRONG BUY"
#             strength = "HIGH"
#         elif score >= 70:
#             signal = "BUY"
#             strength = "MEDIUM"
#         else:
#             signal = "NEUTRAL"
#             strength = "LOW"
#     elif direction == "bearish":
#         if score >= 85:
#             signal = "STRONG SELL"
#             strength = "HIGH"
#         elif score >= 70:
#             signal = "SELL"
#             strength = "MEDIUM"
#         else:
#             signal = "NEUTRAL"
#             strength = "LOW"
#     else:
#         signal = "NEUTRAL"
#         strength = "LOW"

#     return {
#         "signal": signal,
#         "signal_strength": strength,
#         "probability": round(score, 2),
#         "final_score": round(score, 2),
#         "trend": trend,
#         "rsi_signal": rsi_signal(rsi_value),
#         "macd_signal": macd_signal,
#         "volume_strength": volume_strength,
#         "volume_change_percent": round(volume_change_percent, 2),
#     }











# from backend.models.schemas import PatternDetection
# from backend.scanner.indicators.rsi import rsi_signal


# def _clamp(value: float, low: float = 0.0, high: float = 100.0) -> float:
#     return max(low, min(high, value))


# def generate_signal(
#     detection: PatternDetection,
#     trend: str,
#     rsi_value: float | None,
#     macd_signal: str,
#     volume_strength: str,
#     volume_change_percent: float,
# ) -> dict[str, float | str]:

#     direction = (detection.direction or "neutral").lower()

#     score = float(detection.confidence)

#     # ----------------------------------
#     # Breakout Strength
#     # ----------------------------------
#     if detection.breakout:
#         score += 12

#     # ----------------------------------
#     # Direction Bonus
#     # ----------------------------------
#     if direction in {"bullish", "bearish"}:
#         score += 6

#     # ----------------------------------
#     # Trend Confirmation
#     # ----------------------------------
#     if trend in {"STRONG_UPTREND", "UPTREND"} and direction == "bullish":
#         score += 10

#     if trend in {"STRONG_DOWNTREND", "DOWNTREND"} and direction == "bearish":
#         score += 10

#     # ----------------------------------
#     # MACD Confirmation
#     # ----------------------------------
#     if macd_signal in {"BULLISH", "BULLISH_CROSSOVER"}:
#         if direction == "bullish":
#             score += 8
#         else:
#             score -= 5

#     if macd_signal in {"BEARISH", "BEARISH_CROSSOVER"}:
#         if direction == "bearish":
#             score += 8
#         else:
#             score -= 5

#     # ----------------------------------
#     # Volume Confirmation
#     # ----------------------------------
#     if volume_strength == "STRONG":
#         score += 8

#     elif volume_strength == "ABOVE_AVG":
#         score += 5

#     elif volume_strength == "LOW":
#         score -= 4

#     # ----------------------------------
#     # RSI Confirmation
#     # ----------------------------------
#     if rsi_value is not None:

#         if direction == "bullish":

#             if 45 <= rsi_value <= 70:
#                 score += 6

#             elif rsi_value < 35:
#                 score += 8

#             elif rsi_value > 80:
#                 score -= 10

#         elif direction == "bearish":

#             if 30 <= rsi_value <= 55:
#                 score += 6

#             elif rsi_value > 70:
#                 score += 8

#             elif rsi_value < 20:
#                 score -= 10

#     # ----------------------------------
#     # Pattern Quality Bonus
#     # ----------------------------------
#     strong_patterns = {
#         "Cup and Handle",
#         "Inverse Head and Shoulders",
#         "Ascending Triangle",
#         "Bull Flag",
#         "Bull Pennant",
#     }

#     strong_bear_patterns = {
#         "Head and Shoulders",
#         "Descending Triangle",
#         "Bear Flag",
#         "Bear Pennant",
#     }

#     if detection.pattern in strong_patterns:
#         score += 6

#     if detection.pattern in strong_bear_patterns:
#         score += 6

#     # ----------------------------------
#     # Final Score
#     # ----------------------------------
#     score = _clamp(score)

#     # ----------------------------------
#     # Signal Generation
#     # ----------------------------------
#     if direction == "bullish":

#         if score >= 90:
#             signal = "STRONG BUY"
#             strength = "VERY HIGH"

#         elif score >= 80:
#             signal = "BUY"
#             strength = "HIGH"

#         elif score >= 70:
#             signal = "WATCH BUY"
#             strength = "MEDIUM"

#         else:
#             signal = "NEUTRAL"
#             strength = "LOW"

#     elif direction == "bearish":

#         if score >= 90:
#             signal = "STRONG SELL"
#             strength = "VERY HIGH"

#         elif score >= 80:
#             signal = "SELL"
#             strength = "HIGH"

#         elif score >= 70:
#             signal = "WATCH SELL"
#             strength = "MEDIUM"

#         else:
#             signal = "NEUTRAL"
#             strength = "LOW"

#     else:
#         signal = "NEUTRAL"
#         strength = "LOW"

#     return {
#         "signal": signal,
#         "signal_strength": strength,
#         "probability": round(score, 2),
#         "final_score": round(score, 2),
#         "trend": trend,
#         "rsi_signal": rsi_signal(rsi_value),
#         "macd_signal": macd_signal,
#         "volume_strength": volume_strength,
#         "volume_change_percent": round(volume_change_percent, 2),
#     }














from backend.models.schemas import PatternDetection
from backend.scanner.indicators.rsi import rsi_signal


def _clamp(
    value: float,
    low: float = 0.0,
    high: float = 100.0,
) -> float:
    return max(low, min(high, value))


def generate_signal(
    detection: PatternDetection,
    trend: str,
    rsi_value: float | None,
    macd_signal: str,
    volume_strength: str,
    volume_change_percent: float,
) -> dict[str, float | str]:

    direction = (
        detection.direction or "neutral"
    ).lower()

    # Base Pattern Weight
    score = float(
        detection.confidence * 0.65
    )

    # Breakout Confirmation
    if detection.breakout:
        score += 8

    # Direction Bonus
    if direction in {
        "bullish",
        "bearish",
    }:
        score += 4

    # Trend Score
    if direction == "bullish":

        if trend == "STRONG_UPTREND":
            score += 12

        elif trend == "UPTREND":
            score += 7

        elif trend == "SIDEWAYS":
            score -= 4

    elif direction == "bearish":

        if trend == "STRONG_DOWNTREND":
            score += 12

        elif trend == "DOWNTREND":
            score += 7

        elif trend == "SIDEWAYS":
            score -= 4

    # MACD Score
    if direction == "bullish":

        if macd_signal == "BULLISH_CROSSOVER":
            score += 10

        elif macd_signal == "BULLISH":
            score += 6

    elif direction == "bearish":

        if macd_signal == "BEARISH_CROSSOVER":
            score += 10

        elif macd_signal == "BEARISH":
            score += 6

    # RSI Score
    if rsi_value is not None:

        if direction == "bullish":

            if 45 <= rsi_value <= 65:
                score += 6

            elif 35 <= rsi_value <= 75:
                score += 3

            elif rsi_value > 80:
                score -= 5

        elif direction == "bearish":

            if 35 <= rsi_value <= 55:
                score += 6

            elif 25 <= rsi_value <= 65:
                score += 3

            elif rsi_value < 20:
                score -= 5

    # Volume Score
    if volume_strength == "STRONG":
        score += 6

    elif volume_strength == "ABOVE_AVG":
        score += 3

    elif volume_strength == "LOW":
        score -= 3

    # Volume Expansion Bonus
    if volume_change_percent > 50:
        score += 4

    elif volume_change_percent > 20:
        score += 2

    # Multi Timeframe Bonus
    alignment = getattr(
        detection,
        "mtf_alignment",
        "MIXED",
    )

    if alignment == "STRONG_BULLISH":
        score += 12

    elif alignment == "STRONG_BEARISH":
        score += 12

    elif alignment in {
        "BULLISH",
        "BEARISH",
    }:
        score += 6

    elif alignment == "MIXED":
        score -= 5

    # Final Clamp
    score = _clamp(
        score,
        40,
        95,
    )

    # Signal Logic
    if direction == "bullish":

        if score >= 90:
            signal = "STRONG BUY"
            strength = "HIGH"

        elif score >= 75:
            signal = "BUY"
            strength = "MEDIUM"

        else:
            signal = "NEUTRAL"
            strength = "LOW"

    elif direction == "bearish":

        if score >= 90:
            signal = "STRONG SELL"
            strength = "HIGH"

        elif score >= 75:
            signal = "SELL"
            strength = "MEDIUM"

        else:
            signal = "NEUTRAL"
            strength = "LOW"

    else:

        signal = "NEUTRAL"
        strength = "LOW"

    return {
        "signal": signal,
        "signal_strength": strength,
        "probability": round(score, 2),
        "final_score": round(score, 2),
        "trend": trend,
        "rsi_signal": rsi_signal(rsi_value),
        "macd_signal": macd_signal,
        "volume_strength": volume_strength,
        "volume_change_percent": round(
            volume_change_percent,
            2,
        ),
    }