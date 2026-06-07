from datetime import datetime
from enum import Enum
from pydantic import BaseModel, Field


class Timeframe(str, Enum):
    m5 = "5m"
    m15 = "15m"
    m30 = "30m"
    h1 = "1H"
    h4 = "4H"
    d1 = "1D"
    w1 = "1W"


class Market(str, Enum):
    nse = "NSE"
    bse = "BSE"


class PatternDetection(BaseModel):
    pattern: str
    symbol: str
    confidence: float = Field(ge=0, le=100)
    breakout: bool
    timeframe: str
    volume_confirmation: bool = False
    screenshot_url: str | None = None
    detected_at: datetime = Field(default_factory=datetime.utcnow)
    support: float | None = None
    resistance: float | None = None
    direction: str = "neutral"


class ScannerQuery(BaseModel):
    symbols: list[str] | None = None
    market: Market = Market.nse
    universe: str = "NIFTY50"
    timeframe: Timeframe = Timeframe.d1
    min_confidence: float = 60


class WatchlistCreate(BaseModel):
    name: str
    symbols: list[str]


class AlertCreate(BaseModel):
    symbol: str | None = None
    pattern: str | None = None
    min_confidence: float = 85
    channels: list[str] = ["browser"]
