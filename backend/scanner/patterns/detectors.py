# import pandas as pd
# from backend.models.schemas import PatternDetection
# from backend.scanner.indicators.technical import atr, line_slope, near, pivot_points, trend_slope, volume_spike
# from backend.scanner.scoring.confidence import ScoreInputs, confidence_score


# def _detection(pattern: str, symbol: str, timeframe: str, confidence: float, breakout: bool, data: pd.DataFrame, direction: str, support: float | None = None, resistance: float | None = None) -> PatternDetection:
#     return PatternDetection(pattern=pattern, symbol=symbol, confidence=confidence, breakout=breakout, timeframe=timeframe, volume_confirmation=volume_spike(data), support=support, resistance=resistance, direction=direction)


# def detect_head_shoulders(data: pd.DataFrame, symbol: str, timeframe: str) -> list[PatternDetection]:
#     highs, lows = pivot_points(data)
#     if len(highs) < 3 or len(lows) < 2:
#         return []
#     left, head, right = highs[-3:]
#     tol = float(atr(data).iloc[-1] / max(data["close"].iloc[-1], 1e-9) * 2)
#     if head[1] > left[1] and head[1] > right[1] and near(left[1], right[1], max(tol, 0.035)):
#         neckline = sum(p[1] for p in lows[-2:]) / 2
#         breakout = bool(data["close"].iloc[-1] < neckline)
#         shape = min(1.0, (head[1] - max(left[1], right[1])) / max(head[1] * 0.08, 1e-9))
#         score = confidence_score(ScoreInputs(shape, volume_spike(data), breakout, 1 if trend_slope(data["close"]) > 0 else 0.4, 0.9))
#         return [_detection("Head and Shoulders", symbol, timeframe, score, breakout, data, "bearish", support=neckline, resistance=head[1])]
#     return []


# def detect_inverse_head_shoulders(data: pd.DataFrame, symbol: str, timeframe: str) -> list[PatternDetection]:
#     highs, lows = pivot_points(data)
#     if len(lows) < 3 or len(highs) < 2:
#         return []
#     left, head, right = lows[-3:]
#     if head[1] < left[1] and head[1] < right[1] and near(left[1], right[1], 0.04):
#         neckline = sum(p[1] for p in highs[-2:]) / 2
#         breakout = bool(data["close"].iloc[-1] > neckline)
#         shape = min(1.0, (min(left[1], right[1]) - head[1]) / max(abs(head[1]) * 0.08, 1e-9))
#         score = confidence_score(ScoreInputs(shape, volume_spike(data), breakout, 1 if trend_slope(data["close"]) < 0 else 0.4, 0.9))
#         return [_detection("Inverse Head and Shoulders", symbol, timeframe, score, breakout, data, "bullish", support=head[1], resistance=neckline)]
#     return []


# def _multi_touch(data: pd.DataFrame, symbol: str, timeframe: str, top: bool, touches: int) -> list[PatternDetection]:
#     highs, lows = pivot_points(data)
#     pivots = highs if top else lows
#     if len(pivots) < touches:
#         return []
#     chosen = pivots[-touches:]
#     vals = [p[1] for p in chosen]
#     if max(vals) - min(vals) > max(atr(data).iloc[-1] * 2.2, data["close"].iloc[-1] * 0.035):
#         return []
#     level = sum(vals) / len(vals)
#     close = data["close"].iloc[-1]
#     if top:
#         breakout = bool(close < min(data["low"].iloc[p[0]] for p in lows[-touches:]) if len(lows) >= touches else False)
#         name = "Triple Top" if touches == 3 else "Double Top"
#         direction = "bearish"
#     else:
#         breakout = bool(close > max(data["high"].iloc[p[0]] for p in highs[-touches:]) if len(highs) >= touches else False)
#         name = "Triple Bottom" if touches == 3 else "Double Bottom"
#         direction = "bullish"
#     shape = 1 - ((max(vals) - min(vals)) / max(level, 1e-9))
#     trend = trend_slope(data["close"])
#     score = confidence_score(ScoreInputs(shape, volume_spike(data), breakout, 0.8 if (top and trend > 0) or (not top and trend < 0) else 0.45, 0.85))
#     return [_detection(name, symbol, timeframe, score, breakout, data, direction, support=None if top else level, resistance=level if top else None)]


# def detect_double_top(data: pd.DataFrame, symbol: str, timeframe: str) -> list[PatternDetection]: return _multi_touch(data, symbol, timeframe, True, 2)
# def detect_double_bottom(data: pd.DataFrame, symbol: str, timeframe: str) -> list[PatternDetection]: return _multi_touch(data, symbol, timeframe, False, 2)
# def detect_triple_top(data: pd.DataFrame, symbol: str, timeframe: str) -> list[PatternDetection]: return _multi_touch(data, symbol, timeframe, True, 3)
# def detect_triple_bottom(data: pd.DataFrame, symbol: str, timeframe: str) -> list[PatternDetection]: return _multi_touch(data, symbol, timeframe, False, 3)


# def detect_rounding_bottom(data: pd.DataFrame, symbol: str, timeframe: str) -> list[PatternDetection]:
#     close = data["close"].tail(90)
#     if len(close) < 60:
#         return []
#     mid = len(close) // 2
#     left, center, right = close.iloc[:mid].mean(), close.iloc[mid-5:mid+5].mean(), close.iloc[mid:].mean()
#     if center < left * 0.94 and center < right * 0.94 and right > left * 0.98:
#         breakout = bool(close.iloc[-1] > max(close.iloc[:10].max(), close.iloc[-10:].mean()))
#         score = confidence_score(ScoreInputs(0.82, volume_spike(data), breakout, 0.75, 0.8))
#         return [_detection("Rounding Bottom", symbol, timeframe, score, breakout, data, "bullish", support=float(center), resistance=float(max(left, right)))]
#     return []


# def detect_flag_or_pennant(data: pd.DataFrame, symbol: str, timeframe: str, bullish: bool, pennant: bool) -> list[PatternDetection]:
#     if len(data) < 45:
#         return []
#     impulse = data.tail(45).head(18)["close"]
#     consolidation = data.tail(27)
#     impulse_return = impulse.iloc[-1] / impulse.iloc[0] - 1
#     expected = impulse_return > 0.05 if bullish else impulse_return < -0.05
#     if not expected:
#         return []
#     hi_slope = line_slope(pivot_points(consolidation.reset_index(drop=True))[0])
#     lo_slope = line_slope(pivot_points(consolidation.reset_index(drop=True))[1])
#     narrow = (consolidation["high"].max() - consolidation["low"].min()) < abs(impulse.iloc[-1] - impulse.iloc[0]) * 0.7
#     channel_ok = (hi_slope < 0 and lo_slope < 0) if bullish else (hi_slope > 0 and lo_slope > 0)
#     pennant_ok = (hi_slope < 0 < lo_slope) if bullish else (hi_slope > 0 > lo_slope)
#     if narrow and (pennant_ok if pennant else channel_ok):
#         resistance = float(consolidation["high"].max())
#         support = float(consolidation["low"].min())
#         close = float(data["close"].iloc[-1])
#         breakout = close > resistance if bullish else close < support
#         name = ("Bull" if bullish else "Bear") + (" Pennant" if pennant else " Flag")
#         score = confidence_score(ScoreInputs(0.8, volume_spike(data), breakout, 0.9, 0.75))
#         return [_detection(name, symbol, timeframe, score, breakout, data, "bullish" if bullish else "bearish", support, resistance)]
#     return []


# def detect_bull_flag(data, symbol, timeframe): return detect_flag_or_pennant(data, symbol, timeframe, True, False)
# def detect_bear_flag(data, symbol, timeframe): return detect_flag_or_pennant(data, symbol, timeframe, False, False)
# def detect_bull_pennant(data, symbol, timeframe): return detect_flag_or_pennant(data, symbol, timeframe, True, True)
# def detect_bear_pennant(data, symbol, timeframe): return detect_flag_or_pennant(data, symbol, timeframe, False, True)


# def detect_triangles(data: pd.DataFrame, symbol: str, timeframe: str) -> list[PatternDetection]:
#     segment = data.tail(80).reset_index(drop=True)
#     highs, lows = pivot_points(segment)
#     if len(highs) < 3 or len(lows) < 3:
#         return []
#     hs, ls = line_slope(highs[-4:]), line_slope(lows[-4:])
#     resistance = max(p[1] for p in highs[-4:])
#     support = min(p[1] for p in lows[-4:])
#     close = float(segment["close"].iloc[-1])
#     pattern = None
#     direction = "neutral"
#     if abs(hs) < 0.0008 and ls > 0.0008:
#         pattern, direction = "Ascending Triangle", "bullish"
#     elif hs < -0.0008 and abs(ls) < 0.0008:
#         pattern, direction = "bearish", "bearish"
#         pattern = "Descending Triangle"
#     elif hs < -0.0008 and ls > 0.0008:
#         pattern, direction = "Symmetrical Triangle", "neutral"
#     if not pattern:
#         return []
#     breakout = close > resistance if direction == "bullish" else close < support if direction == "bearish" else close > resistance or close < support
#     score = confidence_score(ScoreInputs(0.78, volume_spike(data), breakout, 0.7, 0.78))
#     return [_detection(pattern, symbol, timeframe, score, breakout, data, direction, support, resistance)]


# def detect_channels(data: pd.DataFrame, symbol: str, timeframe: str) -> list[PatternDetection]:
#     segment = data.tail(100).reset_index(drop=True)
#     highs, lows = pivot_points(segment)
#     if len(highs) < 3 or len(lows) < 3:
#         return []
#     hs, ls = line_slope(highs[-5:]), line_slope(lows[-5:])
#     if abs(hs - ls) > 0.004 or abs(hs) < 0.0008:
#         return []
#     pattern = "Rising Channel" if hs > 0 else "Falling Channel"
#     support = min(p[1] for p in lows[-5:])
#     resistance = max(p[1] for p in highs[-5:])
#     close = float(segment["close"].iloc[-1])
#     breakout = close > resistance or close < support
#     score = confidence_score(ScoreInputs(0.76, volume_spike(data), breakout, 0.74, 0.72))
#     return [_detection(pattern, symbol, timeframe, score, breakout, data, "bullish" if hs > 0 else "bearish", support, resistance)]


# def detect_advanced(data: pd.DataFrame, symbol: str, timeframe: str) -> list[PatternDetection]:
#     out: list[PatternDetection] = []
#     segment = data.tail(120)
#     highs, lows = pivot_points(segment.reset_index(drop=True))
#     width = float(segment["high"].max() - segment["low"].min())
#     if width <= 0:
#         return out
#     close = float(segment["close"].iloc[-1])
#     # Cup and handle: rounded recovery followed by a shallow pullback handle.
#     if len(segment) >= 90:
#         cup = segment.tail(100).head(75)["close"]
#         handle = segment.tail(25)["close"]
#         if cup.iloc[0] > cup.min() * 1.08 and cup.iloc[-1] > cup.min() * 1.08 and handle.max() - handle.min() < width * 0.35:
#             resistance = float(max(cup.iloc[0], cup.iloc[-1], handle.max()))
#             breakout = close > resistance
#             out.append(_detection("Cup and Handle", symbol, timeframe, confidence_score(ScoreInputs(0.82, volume_spike(data), breakout, 0.82, 0.8)), breakout, data, "bullish", float(cup.min()), resistance))
#     if len(highs) >= 3 and len(lows) >= 3:
#         res = max(p[1] for p in highs[-4:]); sup = min(p[1] for p in lows[-4:])
#         if (res - sup) / max(close, 1e-9) < 0.08:
#             out.append(_detection("Rectangle", symbol, timeframe, confidence_score(ScoreInputs(0.74, volume_spike(data), close > res or close < sup, 0.65, 0.76)), close > res or close < sup, data, "neutral", sup, res))
#         hs, ls = line_slope(highs[-4:]), line_slope(lows[-4:])
#         if (hs < 0 and ls < 0 and abs(hs) > abs(ls)) or (hs > 0 and ls > 0 and abs(ls) > abs(hs)):
#             out.append(_detection("Wedge", symbol, timeframe, confidence_score(ScoreInputs(0.72, volume_spike(data), close > res or close < sup, 0.65, 0.7)), close > res or close < sup, data, "neutral", sup, res))
#         if hs < -0.0008 and ls > 0.0008 and len(segment) > 80:
#             out.append(_detection("Diamond", symbol, timeframe, confidence_score(ScoreInputs(0.68, volume_spike(data), close > res or close < sup, 0.55, 0.65)), close > res or close < sup, data, "neutral", sup, res))
#     return out


# ALL_DETECTORS = [
#     detect_head_shoulders, detect_inverse_head_shoulders, detect_double_top, detect_double_bottom,
#     detect_triple_top, detect_triple_bottom, detect_rounding_bottom, detect_bull_flag, detect_bear_flag,
#     detect_bull_pennant, detect_bear_pennant, detect_triangles, detect_channels, detect_advanced,
# ]





















import pandas as pd
from backend.models.schemas import PatternDetection
from backend.scanner.indicators.technical import (
    atr,
    line_slope,
    near,
    pivot_points,
    trend_slope,
    volume_spike,
)
from backend.scanner.scoring.confidence import ScoreInputs, confidence_score


def _detection(
    pattern: str,
    symbol: str,
    timeframe: str,
    confidence: float,
    breakout: bool,
    data: pd.DataFrame,
    direction: str,
    support: float | None = None,
    resistance: float | None = None,
) -> PatternDetection:
    return PatternDetection(
        pattern=pattern,
        symbol=symbol,
        confidence=confidence,
        breakout=breakout,
        timeframe=timeframe,
        volume_confirmation=volume_spike(data),
        support=support,
        resistance=resistance,
        direction=direction,
    )


def detect_head_shoulders(
    data: pd.DataFrame, symbol: str, timeframe: str
) -> list[PatternDetection]:
    highs, lows = pivot_points(data)
    if len(highs) < 3 or len(lows) < 2:
        return []
    left, head, right = highs[-3:]
    tol = float(atr(data).iloc[-1] / max(data["close"].iloc[-1], 1e-9) * 2)
    if (
        head[1] > left[1]
        and head[1] > right[1]
        and near(left[1], right[1], max(tol, 0.035))
    ):
        neckline = sum(p[1] for p in lows[-2:]) / 2
        breakout = bool(data["close"].iloc[-1] < neckline)
        shape = min(
            1.0, (head[1] - max(left[1], right[1])) / max(head[1] * 0.08, 1e-9)
        )
        score = confidence_score(
            ScoreInputs(
                shape,
                volume_spike(data),
                breakout,
                1 if trend_slope(data["close"]) > 0 else 0.4,
                0.9,
            )
        )
        return [
            _detection(
                "Head and Shoulders",
                symbol,
                timeframe,
                score,
                breakout,
                data,
                "bearish",
                support=neckline,
                resistance=head[1],
            )
        ]
    return []


def detect_inverse_head_shoulders(
    data: pd.DataFrame, symbol: str, timeframe: str
) -> list[PatternDetection]:
    highs, lows = pivot_points(data)
    if len(lows) < 3 or len(highs) < 2:
        return []
    left, head, right = lows[-3:]
    if head[1] < left[1] and head[1] < right[1] and near(left[1], right[1], 0.04):
        neckline = sum(p[1] for p in highs[-2:]) / 2
        breakout = bool(data["close"].iloc[-1] > neckline)
        shape = min(
            1.0,
            (min(left[1], right[1]) - head[1]) / max(abs(head[1]) * 0.08, 1e-9),
        )
        score = confidence_score(
            ScoreInputs(
                shape,
                volume_spike(data),
                breakout,
                1 if trend_slope(data["close"]) < 0 else 0.4,
                0.9,
            )
        )
        return [
            _detection(
                "Inverse Head and Shoulders",
                symbol,
                timeframe,
                score,
                breakout,
                data,
                "bullish",
                support=head[1],
                resistance=neckline,
            )
        ]
    return []


def _multi_touch(
    data: pd.DataFrame, symbol: str, timeframe: str, top: bool, touches: int
) -> list[PatternDetection]:
    highs, lows = pivot_points(data)
    pivots = highs if top else lows
    if len(pivots) < touches:
        return []
    chosen = pivots[-touches:]
    vals = [p[1] for p in chosen]
    if max(vals) - min(vals) > max(
        atr(data).iloc[-1] * 2.2, data["close"].iloc[-1] * 0.035
    ):
        return []
    level = sum(vals) / len(vals)
    close = data["close"].iloc[-1]
    if top:
        breakout = bool(
            close < min(data["low"].iloc[p[0]] for p in lows[-touches:])
            if len(lows) >= touches
            else False
        )
        name = "Triple Top" if touches == 3 else "Double Top"
        direction = "bearish"
    else:
        breakout = bool(
            close > max(data["high"].iloc[p[0]] for p in highs[-touches:])
            if len(highs) >= touches
            else False
        )
        name = "Triple Bottom" if touches == 3 else "Double Bottom"
        direction = "bullish"
    shape = 1 - ((max(vals) - min(vals)) / max(level, 1e-9))
    trend = trend_slope(data["close"])
    score = confidence_score(
        ScoreInputs(
            shape,
            volume_spike(data),
            breakout,
            0.8 if (top and trend > 0) or (not top and trend < 0) else 0.45,
            0.85,
        )
    )
    return [
        _detection(
            name,
            symbol,
            timeframe,
            score,
            breakout,
            data,
            direction,
            support=None if top else level,
            resistance=level if top else None,
        )
    ]


def detect_double_top(data: pd.DataFrame, symbol: str, timeframe: str) -> list[PatternDetection]:
    return _multi_touch(data, symbol, timeframe, True, 2)


def detect_double_bottom(data: pd.DataFrame, symbol: str, timeframe: str) -> list[PatternDetection]:
    return _multi_touch(data, symbol, timeframe, False, 2)


def detect_triple_top(data: pd.DataFrame, symbol: str, timeframe: str) -> list[PatternDetection]:
    return _multi_touch(data, symbol, timeframe, True, 3)


def detect_triple_bottom(data: pd.DataFrame, symbol: str, timeframe: str) -> list[PatternDetection]:
    return _multi_touch(data, symbol, timeframe, False, 3)


def detect_rounding_bottom(
    data: pd.DataFrame, symbol: str, timeframe: str
) -> list[PatternDetection]:
    close = data["close"].tail(90)
    if len(close) < 60:
        return []
    mid = len(close) // 2
    left, center, right = (
        close.iloc[:mid].mean(),
        close.iloc[mid - 5 : mid + 5].mean(),
        close.iloc[mid:].mean(),
    )
    if center < left * 0.94 and center < right * 0.94 and right > left * 0.98:
        breakout = bool(
            close.iloc[-1] > max(close.iloc[:10].max(), close.iloc[-10:].mean())
        )
        score = confidence_score(
            ScoreInputs(0.82, volume_spike(data), breakout, 0.75, 0.8)
        )
        return [
            _detection(
                "Rounding Bottom",
                symbol,
                timeframe,
                score,
                breakout,
                data,
                "bullish",
                support=float(center),
                resistance=float(max(left, right)),
            )
        ]
    return []


def detect_flag_or_pennant(
    data: pd.DataFrame,
    symbol: str,
    timeframe: str,
    bullish: bool,
    pennant: bool,
) -> list[PatternDetection]:
    if len(data) < 45:
        return []
    impulse = data.tail(45).head(18)["close"]
    consolidation = data.tail(27)
    impulse_return = impulse.iloc[-1] / impulse.iloc[0] - 1
    expected = impulse_return > 0.05 if bullish else impulse_return < -0.05
    if not expected:
        return []
    hi_slope = line_slope(pivot_points(consolidation.reset_index(drop=True))[0])
    lo_slope = line_slope(pivot_points(consolidation.reset_index(drop=True))[1])
    narrow = (
        consolidation["high"].max() - consolidation["low"].min()
    ) < abs(impulse.iloc[-1] - impulse.iloc[0]) * 0.7
    channel_ok = (
        (hi_slope < 0 and lo_slope < 0)
        if bullish
        else (hi_slope > 0 and lo_slope > 0)
    )
    pennant_ok = (
        (hi_slope < 0 < lo_slope) if bullish else (hi_slope > 0 > lo_slope)
    )
    if narrow and (pennant_ok if pennant else channel_ok):
        resistance = float(consolidation["high"].max())
        support = float(consolidation["low"].min())
        close = float(data["close"].iloc[-1])
        breakout = close > resistance if bullish else close < support
        name = ("Bull" if bullish else "Bear") + (
            " Pennant" if pennant else " Flag"
        )
        score = confidence_score(
            ScoreInputs(0.8, volume_spike(data), breakout, 0.9, 0.75)
        )
        return [
            _detection(
                name,
                symbol,
                timeframe,
                score,
                breakout,
                data,
                "bullish" if bullish else "bearish",
                support,
                resistance,
            )
        ]
    return []


def detect_bull_flag(data, symbol, timeframe):
    return detect_flag_or_pennant(data, symbol, timeframe, True, False)


def detect_bear_flag(data, symbol, timeframe):
    return detect_flag_or_pennant(data, symbol, timeframe, False, False)


def detect_bull_pennant(data, symbol, timeframe):
    return detect_flag_or_pennant(data, symbol, timeframe, True, True)


def detect_bear_pennant(data, symbol, timeframe):
    return detect_flag_or_pennant(data, symbol, timeframe, False, True)


def detect_triangles(
    data: pd.DataFrame, symbol: str, timeframe: str
) -> list[PatternDetection]:
    segment = data.tail(80).reset_index(drop=True)
    highs, lows = pivot_points(segment)
    if len(highs) < 3 or len(lows) < 3:
        return []
    hs, ls = line_slope(highs[-4:]), line_slope(lows[-4:])
    resistance = max(p[1] for p in highs[-4:])
    support = min(p[1] for p in lows[-4:])
    close = float(segment["close"].iloc[-1])
    pattern = None
    direction = "neutral"
    if abs(hs) < 0.0008 and ls > 0.0008:
        pattern, direction = "Ascending Triangle", "bullish"
    elif hs < -0.0008 and abs(ls) < 0.0008:
        pattern, direction = "bearish", "bearish"
        pattern = "Descending Triangle"
    elif hs < -0.0008 and ls > 0.0008:
        pattern, direction = "Symmetrical Triangle", "neutral"
    if not pattern:
        return []
    breakout = (
        close > resistance
        if direction == "bullish"
        else close < support
        if direction == "bearish"
        else close > resistance or close < support
    )
    score = confidence_score(
        ScoreInputs(0.78, volume_spike(data), breakout, 0.7, 0.78)
    )
    return [
        _detection(
            pattern,
            symbol,
            timeframe,
            score,
            breakout,
            data,
            direction,
            support,
            resistance,
        )
    ]


def detect_channels(
    data: pd.DataFrame, symbol: str, timeframe: str
) -> list[PatternDetection]:
    segment = data.tail(100).reset_index(drop=True)
    highs, lows = pivot_points(segment)
    if len(highs) < 3 or len(lows) < 3:
        return []
    hs, ls = line_slope(highs[-5:]), line_slope(lows[-5:])
    if abs(hs - ls) > 0.004 or abs(hs) < 0.0008:
        return []
    pattern = "Rising Channel" if hs > 0 else "Falling Channel"
    support = min(p[1] for p in lows[-5:])
    resistance = max(p[1] for p in highs[-5:])
    close = float(segment["close"].iloc[-1])
    breakout = close > resistance or close < support
    score = confidence_score(
        ScoreInputs(0.76, volume_spike(data), breakout, 0.74, 0.72)
    )
    return [
        _detection(
            pattern,
            symbol,
            timeframe,
            score,
            breakout,
            data,
            "bullish" if hs > 0 else "bearish",
            support,
            resistance,
        )
    ]


def detect_advanced(
    data: pd.DataFrame,
    symbol: str,
    timeframe: str,
) -> list[PatternDetection]:

    out: list[PatternDetection] = []

    if data.empty:
        return out

    required = ["high", "low", "close"]

    if not all(col in data.columns for col in required):
        return out

    segment = data.tail(120).copy()

    if len(segment) < 30:
        return out

    try:

        highs, lows = pivot_points(segment.reset_index(drop=True))

        high_series = pd.to_numeric(segment["high"], errors="coerce").dropna()

        low_series = pd.to_numeric(segment["low"], errors="coerce").dropna()

        close_series = pd.to_numeric(segment["close"], errors="coerce").dropna()

        if high_series.empty or low_series.empty or close_series.empty:
            return out

        width = float(high_series.max() - low_series.min())

        if width <= 0:
            return out

        close = float(close_series.iloc[-1])

    except Exception as e:
        print(f"detect_advanced failed for {symbol}: {e}")
        return out

    # Cup and Handle
    if len(segment) >= 90:

        cup = segment.tail(100).head(75)["close"]
        handle = segment.tail(25)["close"]

        try:

            if (
                cup.iloc[0] > cup.min() * 1.08
                and cup.iloc[-1] > cup.min() * 1.08
                and (handle.max() - handle.min()) < width * 0.35
            ):

                resistance = float(
                    max(
                        cup.iloc[0],
                        cup.iloc[-1],
                        handle.max(),
                    )
                )

                breakout = close > resistance

                out.append(
                    _detection(
                        "Cup and Handle",
                        symbol,
                        timeframe,
                        confidence_score(
                            ScoreInputs(
                                0.82,
                                volume_spike(data),
                                breakout,
                                0.82,
                                0.8,
                            )
                        ),
                        breakout,
                        data,
                        "bullish",
                        float(cup.min()),
                        resistance,
                    )
                )

        except Exception:
            pass

    if len(highs) >= 3 and len(lows) >= 3:

        try:

            res = max(p[1] for p in highs[-4:])

            sup = min(p[1] for p in lows[-4:])

            breakout = close > res or close < sup

            if ((res - sup) / max(close, 1e-9)) < 0.08:

                out.append(
                    _detection(
                        "Rectangle",
                        symbol,
                        timeframe,
                        confidence_score(
                            ScoreInputs(
                                0.74,
                                volume_spike(data),
                                breakout,
                                0.65,
                                0.76,
                            )
                        ),
                        breakout,
                        data,
                        "neutral",
                        sup,
                        res,
                    )
                )

            hs = line_slope(highs[-4:])

            ls = line_slope(lows[-4:])

            if (hs < 0 and ls < 0 and abs(hs) > abs(ls)) or (
                hs > 0 and ls > 0 and abs(ls) > abs(hs)
            ):

                out.append(
                    _detection(
                        "Wedge",
                        symbol,
                        timeframe,
                        confidence_score(
                            ScoreInputs(
                                0.72,
                                volume_spike(data),
                                breakout,
                                0.65,
                                0.7,
                            )
                        ),
                        breakout,
                        data,
                        "neutral",
                        sup,
                        res,
                    )
                )

            if hs < -0.0008 and ls > 0.0008 and len(segment) > 80:

                out.append(
                    _detection(
                        "Diamond",
                        symbol,
                        timeframe,
                        confidence_score(
                            ScoreInputs(
                                0.68,
                                volume_spike(data),
                                breakout,
                                0.55,
                                0.65,
                            )
                        ),
                        breakout,
                        data,
                        "neutral",
                        sup,
                        res,
                    )
                )

        except Exception as e:
            print(f"Advanced pattern error {symbol}: {e}")

    return out


ALL_DETECTORS = [
    detect_head_shoulders,
    detect_inverse_head_shoulders,
    detect_double_top,
    detect_double_bottom,
    detect_triple_top,
    detect_triple_bottom,
    detect_rounding_bottom,
    detect_bull_flag,
    detect_bear_flag,
    detect_bull_pennant,
    detect_bear_pennant,
    detect_triangles,
    detect_channels,
    detect_advanced,
]