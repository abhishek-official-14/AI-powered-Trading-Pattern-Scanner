# from datetime import datetime
# from enum import Enum
# from pydantic import BaseModel, Field


# class Timeframe(str, Enum):
#     m5 = "5m"
#     m15 = "15m"
#     m30 = "30m"
#     h1 = "1H"
#     h4 = "4H"
#     d1 = "1D"
#     w1 = "1W"


# class Market(str, Enum):
#     nse = "NSE"
#     bse = "BSE"


# class PatternDetection(BaseModel):
#     pattern: str
#     symbol: str
#     confidence: float = Field(ge=0, le=100)
#     breakout: bool
#     timeframe: str
#     volume_confirmation: bool = False
#     screenshot_url: str | None = None
#     detected_at: datetime = Field(default_factory=datetime.utcnow)
#     support: float | None = None
#     resistance: float | None = None
#     direction: str = "neutral"


# class ScannerQuery(BaseModel):
#     symbols: list[str] | None = None
#     market: Market = Market.nse
#     universe: str = "NIFTY50"
#     timeframe: Timeframe = Timeframe.d1
#     min_confidence: float = 60


# class WatchlistCreate(BaseModel):
#     name: str
#     symbols: list[str]


# class AlertCreate(BaseModel):
#     symbol: str | None = None
#     pattern: str | None = None
#     min_confidence: float = 85
#     channels: list[str] = ["browser"]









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

    signal: str = "NEUTRAL"
    signal_strength: str = "MEDIUM"
    probability: float = Field(default=0, ge=0, le=100)

    entry: float | None = None
    stoploss: float | None = None
    target1: float | None = None
    target2: float | None = None
    risk_reward: float | None = None

    trend: str = "SIDEWAYS"
    rsi: float | None = None
    rsi_signal: str | None = None
    macd_signal: str | None = None

    volume_strength: str | None = None
    volume_change_percent: float | None = None
    
    mtf_alignment: str = "MIXED"

    trend_1h: str | None = None
    trend_4h: str | None = None
    trend_1d: str | None = None

    final_score: float = Field(default=0, ge=0, le=100)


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
    channels: list[str] = Field(default_factory=lambda: ["browser"])





