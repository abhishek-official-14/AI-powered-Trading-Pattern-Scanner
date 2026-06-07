from fastapi import APIRouter, Depends, Query
from sqlalchemy import desc, select
from sqlalchemy.ext.asyncio import AsyncSession
from backend.database.base import PatternDetectionRecord
from backend.database.session import get_db
from backend.models.schemas import Market, PatternDetection, ScannerQuery, Timeframe
from backend.scanner.engine.scanner import ScannerEngine

router = APIRouter(prefix="/scanner", tags=["scanner"])
engine = ScannerEngine()


@router.get("/live", response_model=list[PatternDetection])
async def live_scanner(market: Market = Market.nse, universe: str = "NIFTY50", timeframe: Timeframe = Timeframe.d1, min_confidence: float = Query(60, ge=0, le=100), symbols: str | None = None, db: AsyncSession = Depends(get_db)):
    query = ScannerQuery(market=market, universe=universe, timeframe=timeframe, min_confidence=min_confidence, symbols=symbols.split(",") if symbols else None)
    return await engine.scan(query, db)


@router.get("/history")
async def history(symbol: str | None = None, pattern: str | None = None, limit: int = Query(100, le=500), db: AsyncSession = Depends(get_db)):
    stmt = select(PatternDetectionRecord).order_by(desc(PatternDetectionRecord.detected_at)).limit(limit)
    if symbol:
        stmt = stmt.where(PatternDetectionRecord.symbol == symbol.upper())
    if pattern:
        stmt = stmt.where(PatternDetectionRecord.pattern.ilike(f"%{pattern}%"))
    rows = (await db.execute(stmt)).scalars().all()
    return rows
