from backend.scanner.indicators.ema import trend_label
from backend.services.market_data import fetch_ohlcv_cached


def get_mtf_alignment(
    symbol: str,
    market: str = "NSE",
):
    try:
        data_1h = fetch_ohlcv_cached(symbol, market, "1H")
        data_4h = fetch_ohlcv_cached(symbol, market, "4H")
        data_1d = fetch_ohlcv_cached(symbol, market, "1D")

        trend_1h = trend_label(data_1h)
        trend_4h = trend_label(data_4h)
        trend_1d = trend_label(data_1d)

        bullish = sum(
            t in {"UPTREND", "STRONG_UPTREND"}
            for t in [trend_1h, trend_4h, trend_1d]
        )

        bearish = sum(
            t in {"DOWNTREND", "STRONG_DOWNTREND"}
            for t in [trend_1h, trend_4h, trend_1d]
        )

        if bullish == 3:
            alignment = "STRONG_BULLISH"
        elif bearish == 3:
            alignment = "STRONG_BEARISH"
        elif bullish >= 2:
            alignment = "BULLISH"
        elif bearish >= 2:
            alignment = "BEARISH"
        else:
            alignment = "MIXED"

        return {
            "mtf_alignment": alignment,
            "trend_1h": trend_1h,
            "trend_4h": trend_4h,
            "trend_1d": trend_1d,
        }

    except Exception:
        return {
            "mtf_alignment": "MIXED",
            "trend_1h": None,
            "trend_4h": None,
            "trend_1d": None,
        }