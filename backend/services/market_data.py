# from functools import lru_cache
# import pandas as pd
# import yfinance as yf
# from backend.scanner.indicators.technical import normalize_ohlcv

# NIFTY_50 = ["RELIANCE", "TCS", "HDFCBANK", "ICICIBANK", "INFY", "SBIN", "BHARTIARTL", "ITC", "LT", "HINDUNILVR", "KOTAKBANK", "AXISBANK", "BAJFINANCE", "ASIANPAINT", "MARUTI", "SUNPHARMA", "TITAN", "ULTRACEMCO", "WIPRO", "ONGC"]
# NIFTY_100 = NIFTY_50 + ["ADANIENT", "ADANIPORTS", "BAJAJFINSV", "BRITANNIA", "CIPLA", "COALINDIA", "DIVISLAB", "DRREDDY", "EICHERMOT", "GRASIM", "HCLTECH", "HEROMOTOCO", "HINDALCO", "JSWSTEEL", "M&M", "NESTLEIND", "NTPC", "POWERGRID", "TATACONSUM", "TATAMOTORS"]
# NIFTY_500 = NIFTY_100


# def universe_symbols(name: str) -> list[str]:
#     key = name.upper().replace(" ", "")
#     if key in {"NIFTY100", "NIFTY_100"}:
#         return NIFTY_100
#     if key in {"NIFTY500", "NIFTY_500"}:
#         return NIFTY_500
#     return NIFTY_50


# def yahoo_symbol(symbol: str, market: str = "NSE") -> str:
#     if symbol.endswith((".NS", ".BO")):
#         return symbol
#     return f"{symbol}.BO" if market.upper() == "BSE" else f"{symbol}.NS"


# @lru_cache(maxsize=512)
# def fetch_ohlcv_cached(symbol: str, market: str, timeframe: str) -> pd.DataFrame:
#     interval_map = {"5m": "5m", "15m": "15m", "30m": "30m", "1H": "60m", "4H": "60m", "1D": "1d", "1W": "1wk"}
#     period_map = {"5m": "30d", "15m": "60d", "30m": "60d", "1H": "730d", "4H": "730d", "1D": "2y", "1W": "5y"}
#     raw = yf.download(yahoo_symbol(symbol, market), period=period_map.get(timeframe, "2y"), interval=interval_map.get(timeframe, "1d"), progress=False, auto_adjust=False, threads=False)
#     data = normalize_ohlcv(raw)
#     if timeframe == "4H" and not data.empty:
#         data = data.resample("4h").agg({"open": "first", "high": "max", "low": "min", "close": "last", "volume": "sum"}).dropna()
#     return data














from functools import lru_cache
import time

import pandas as pd
import yfinance as yf

from backend.scanner.indicators.technical import normalize_ohlcv

NIFTY_50 = [
    "ADANIENT",
    "ADANIPORTS",
    "APOLLOHOSP",
    "ASIANPAINT",
    "AXISBANK",
    "BAJAJ-AUTO",
    "BAJFINANCE",
    "BAJAJFINSV",
    "BEL",
    "BHARTIARTL",
    "BPCL",
    "BRITANNIA",
    "CIPLA",
    "COALINDIA",
    "DRREDDY",
    "EICHERMOT",
    "ETERNAL",
    "GRASIM",
    "HCLTECH",
    "HDFCBANK",
    "HDFCLIFE",
    "HEROMOTOCO",
    "HINDALCO",
    "HINDUNILVR",
    "ICICIBANK",
    "INDUSINDBK",
    "INFY",
    "ITC",
    "JIOFIN",
    "JSWSTEEL",
    "KOTAKBANK",
    "LT",
    "M&M",
    "MARUTI",
    "NESTLEIND",
    "NTPC",
    "ONGC",
    "POWERGRID",
    "RELIANCE",
    "SBILIFE",
    "SBIN",
    "SHRIRAMFIN",
    "SUNPHARMA",
    "TATACONSUM",
    "TATAMOTORS",
    "TATASTEEL",
    "TCS",
    "TECHM",
    "TITAN",
    "TRENT",
    "ULTRACEMCO",
    "WIPRO",
]

NIFTY_100 = NIFTY_50 + [
    "ADANIENT",
    "ADANIPORTS",
    "BAJAJFINSV",
    "BRITANNIA",
    "CIPLA",
    "COALINDIA",
    "DIVISLAB",
    "DRREDDY",
    "EICHERMOT",
    "GRASIM",
    "HCLTECH",
    "HEROMOTOCO",
    "HINDALCO",
    "JSWSTEEL",
    "M&M",
    "NESTLEIND",
    "NTPC",
    "POWERGRID",
    "TATACONSUM",
    "TATAMOTORS",
]

NIFTY_500 = NIFTY_100


def universe_symbols(name: str) -> list[str]:

    key = name.upper().replace(" ", "")

    if key in {"NIFTY100", "NIFTY_100"}:
        return NIFTY_100

    if key in {"NIFTY500", "NIFTY_500"}:
        return NIFTY_500

    return NIFTY_50


def yahoo_symbol(
    symbol: str,
    market: str = "NSE",
) -> str:

    if symbol.endswith((".NS", ".BO")):
        return symbol

    return (
        f"{symbol}.BO"
        if market.upper() == "BSE"
        else f"{symbol}.NS"
    )


@lru_cache(maxsize=512)
def fetch_ohlcv_cached(
    symbol: str,
    market: str,
    timeframe: str,
) -> pd.DataFrame:

    interval_map = {
        "5m": "5m",
        "15m": "15m",
        "30m": "30m",
        "1H": "60m",
        "4H": "60m",
        "1D": "1d",
        "1W": "1wk",
    }

    period_map = {
        "5m": "30d",
        "15m": "60d",
        "30m": "60d",
        "1H": "730d",
        "4H": "730d",
        "1D": "2y",
        "1W": "5y",
    }

    raw = pd.DataFrame()

    for attempt in range(3):

        try:

            raw = yf.download(
                yahoo_symbol(symbol, market),
                period=period_map.get(
                    timeframe,
                    "2y",
                ),
                interval=interval_map.get(
                    timeframe,
                    "1d",
                ),
                progress=False,
                auto_adjust=True,
                threads=False,
            )

            if not raw.empty:
                break

        except Exception as e:

            print(
                f"Download failed "
                f"{symbol} "
                f"(attempt {attempt+1}): {e}"
            )

            time.sleep(2)

    if raw.empty:
        return pd.DataFrame()

    try:
        data = normalize_ohlcv(raw)

        if data.empty:
            return pd.DataFrame()

        if timeframe == "4H":

            data = (
                data.resample("4h")
                .agg(
                    {
                        "open": "first",
                        "high": "max",
                        "low": "min",
                        "close": "last",
                        "volume": "sum",
                    }
                )
                .dropna()
            )

        return data

    except Exception as e:

        print(
            f"Normalization failed "
            f"for {symbol}: {e}"
        )

        return pd.DataFrame()