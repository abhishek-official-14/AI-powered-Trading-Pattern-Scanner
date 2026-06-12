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














# from functools import lru_cache
# import time

# import pandas as pd
# import yfinance as yf

# from backend.scanner.indicators.technical import normalize_ohlcv

# NIFTY_50 = [
#     "ADANIENT",
#     "ADANIPORTS",
#     "APOLLOHOSP",
#     "ASIANPAINT",
#     "AXISBANK",
#     "BAJAJ-AUTO",
#     "BAJFINANCE",
#     "BAJAJFINSV",
#     "BEL",
#     "BHARTIARTL",
#     "BPCL",
#     "BRITANNIA",
#     "CIPLA",
#     "COALINDIA",
#     "DRREDDY",
#     "EICHERMOT",
#     "ETERNAL",
#     "GRASIM",
#     "HCLTECH",
#     "HDFCBANK",
#     "HDFCLIFE",
#     "HEROMOTOCO",
#     "HINDALCO",
#     "HINDUNILVR",
#     "ICICIBANK",
#     "INDUSINDBK",
#     "INFY",
#     "ITC",
#     "JIOFIN",
#     "JSWSTEEL",
#     "KOTAKBANK",
#     "LT",
#     "M&M",
#     "MARUTI",
#     "NESTLEIND",
#     "NTPC",
#     "ONGC",
#     "POWERGRID",
#     "RELIANCE",
#     "SBILIFE",
#     "SBIN",
#     "SHRIRAMFIN",
#     "SUNPHARMA",
#     "TATACONSUM",
#     "TATAMOTORS",
#     "TATASTEEL",
#     "TCS",
#     "TECHM",
#     "TITAN",
#     "TRENT",
#     "ULTRACEMCO",
#     "WIPRO",
# ]

# NIFTY_100 = NIFTY_50 + [
#     "ADANIENT",
#     "ADANIPORTS",
#     "BAJAJFINSV",
#     "BRITANNIA",
#     "CIPLA",
#     "COALINDIA",
#     "DIVISLAB",
#     "DRREDDY",
#     "EICHERMOT",
#     "GRASIM",
#     "HCLTECH",
#     "HEROMOTOCO",
#     "HINDALCO",
#     "JSWSTEEL",
#     "M&M",
#     "NESTLEIND",
#     "NTPC",
#     "POWERGRID",
#     "TATACONSUM",
#     "TATAMOTORS",
# ]

# NIFTY_500 = NIFTY_100


# def universe_symbols(name: str) -> list[str]:

#     key = name.upper().replace(" ", "")

#     if key in {"NIFTY100", "NIFTY_100"}:
#         return NIFTY_100

#     if key in {"NIFTY500", "NIFTY_500"}:
#         return NIFTY_500

#     return NIFTY_50


# def yahoo_symbol(
#     symbol: str,
#     market: str = "NSE",
# ) -> str:

#     if symbol.endswith((".NS", ".BO")):
#         return symbol

#     return (
#         f"{symbol}.BO"
#         if market.upper() == "BSE"
#         else f"{symbol}.NS"
#     )


# @lru_cache(maxsize=512)
# def fetch_ohlcv_cached(
#     symbol: str,
#     market: str,
#     timeframe: str,
# ) -> pd.DataFrame:

#     interval_map = {
#         "5m": "5m",
#         "15m": "15m",
#         "30m": "30m",
#         "1H": "60m",
#         "4H": "60m",
#         "1D": "1d",
#         "1W": "1wk",
#     }

#     period_map = {
#         "5m": "30d",
#         "15m": "60d",
#         "30m": "60d",
#         "1H": "730d",
#         "4H": "730d",
#         "1D": "2y",
#         "1W": "5y",
#     }

#     raw = pd.DataFrame()

#     for attempt in range(3):

#         try:

#             raw = yf.download(
#                 yahoo_symbol(symbol, market),
#                 period=period_map.get(
#                     timeframe,
#                     "2y",
#                 ),
#                 interval=interval_map.get(
#                     timeframe,
#                     "1d",
#                 ),
#                 progress=False,
#                 auto_adjust=True,
#                 threads=False,
#             )

#             if not raw.empty:
#                 break

#         except Exception as e:

#             print(
#                 f"Download failed "
#                 f"{symbol} "
#                 f"(attempt {attempt+1}): {e}"
#             )

#             time.sleep(2)

#     if raw.empty:
#         return pd.DataFrame()

#     try:
#         data = normalize_ohlcv(raw)

#         if data.empty:
#             return pd.DataFrame()

#         if timeframe == "4H":

#             data = (
#                 data.resample("4h")
#                 .agg(
#                     {
#                         "open": "first",
#                         "high": "max",
#                         "low": "min",
#                         "close": "last",
#                         "volume": "sum",
#                     }
#                 )
#                 .dropna()
#             )

#         return data

#     except Exception as e:

#         print(
#             f"Normalization failed "
#             f"for {symbol}: {e}"
#         )

#         return pd.DataFrame()
















# market_data.py

from functools import lru_cache
from pathlib import Path
from datetime import datetime, timedelta
import json
import time

import pandas as pd
import yfinance as yf

from backend.scanner.indicators.technical import normalize_ohlcv

DATA_FILE = (
    Path(__file__).resolve().parent.parent
    / "data"
    / "nifty_lists.json"
)


def download_nifty_lists():

    urls = {
        "NIFTY50":
        "https://archives.nseindia.com/content/indices/ind_nifty50list.csv",

        "NIFTY100":
        "https://archives.nseindia.com/content/indices/ind_nifty100list.csv",

        "NIFTY500":
        "https://archives.nseindia.com/content/indices/ind_nifty500list.csv",
    }

    data = {
        "updated_at": datetime.now().isoformat()
    }

    try:

        for key, url in urls.items():

            df = pd.read_csv(url)

            symbols = (
                df["Symbol"]
                .dropna()
                .astype(str)
                .str.strip()
                .unique()
                .tolist()
            )

            data[key] = sorted(symbols)

        DATA_FILE.parent.mkdir(
            parents=True,
            exist_ok=True,
        )

        with open(
            DATA_FILE,
            "w",
            encoding="utf-8",
        ) as f:

            json.dump(
                data,
                f,
                indent=2,
            )

        print(
            "NIFTY lists updated successfully"
        )

        return data

    except Exception as e:

        print(
            f"NIFTY update failed: {e}"
        )

        return None


def load_nifty_lists():

    if not DATA_FILE.exists():

        fresh = download_nifty_lists()

        if fresh:
            return fresh

        return {
            "NIFTY50": [],
            "NIFTY100": [],
            "NIFTY500": [],
        }

    with open(
        DATA_FILE,
        "r",
        encoding="utf-8",
    ) as f:

        data = json.load(f)

    try:

        updated_at = datetime.fromisoformat(
            data["updated_at"]
        )

        if (
            datetime.now() - updated_at
            > timedelta(days=7)
        ):

            fresh = download_nifty_lists()

            if fresh:
                return fresh

    except Exception:
        pass

    return data


NIFTY_DATA = load_nifty_lists()


def universe_symbols(name: str) -> list[str]:

    key = (
        name.upper()
        .replace(" ", "")
        .replace("_", "")
    )

    if key == "NIFTY100":
        return NIFTY_DATA.get(
            "NIFTY100",
            [],
        )

    if key == "NIFTY500":
        return NIFTY_DATA.get(
            "NIFTY500",
            [],
        )

    return NIFTY_DATA.get(
        "NIFTY50",
        [],
    )


def yahoo_symbol(
    symbol: str,
    market: str = "NSE",
) -> str:

    if symbol.endswith(
        (".NS", ".BO")
    ):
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

    ticker = yahoo_symbol(
        symbol,
        market,
    )

    raw = pd.DataFrame()

    for attempt in range(3):

        try:

            raw = yf.download(
                ticker,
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
                f"{ticker} "
                f"(attempt {attempt+1}): {e}"
            )

            time.sleep(2)

    if raw.empty:

        print(
            f"No data found for {ticker}"
        )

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
            f"for {ticker}: {e}"
        )

        return pd.DataFrame()

