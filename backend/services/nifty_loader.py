import json
from pathlib import Path
from datetime import datetime, timedelta

import pandas as pd

DATA_FILE = (
    Path(__file__).resolve().parent.parent
    / "data"
    / "nifty_lists.json"
)

NIFTY50_URL = (
    "https://archives.nseindia.com/content/indices/"
    "ind_nifty50list.csv"
)


def download_nifty50():
    df = pd.read_csv(NIFTY50_URL)

    symbols = (
        df["Symbol"]
        .dropna()
        .astype(str)
        .tolist()
    )

    DATA_FILE.parent.mkdir(
        parents=True,
        exist_ok=True,
    )

    with open(DATA_FILE, "w", encoding="utf-8") as f:
        json.dump(
            {
                "updated_at": datetime.now().isoformat(),
                "NIFTY50": symbols,
            },
            f,
            indent=2,
        )

    return symbols


def load_nifty50():

    if not DATA_FILE.exists():
        return download_nifty50()

    with open(DATA_FILE, "r", encoding="utf-8") as f:
        data = json.load(f)

    updated_at = datetime.fromisoformat(
        data["updated_at"]
    )

    if datetime.now() - updated_at > timedelta(days=7):
        return download_nifty50()

    return data["NIFTY50"]