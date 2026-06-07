from fastapi import APIRouter, Depends
from sqlalchemy import insert, select
from sqlalchemy.ext.asyncio import AsyncSession
from backend.database.base import Watchlist, WatchlistItem
from backend.database.session import get_db
from backend.models.schemas import WatchlistCreate

router = APIRouter(prefix="/watchlists", tags=["watchlists"])


@router.post("")
async def create_watchlist(payload: WatchlistCreate, db: AsyncSession = Depends(get_db)):
    result = await db.execute(insert(Watchlist).values(name=payload.name).returning(Watchlist.id))
    watchlist_id = result.scalar_one()
    for symbol in payload.symbols:
        await db.execute(insert(WatchlistItem).values(watchlist_id=watchlist_id, symbol=symbol.upper()))
    await db.commit()
    return {"id": watchlist_id, "name": payload.name, "symbols": payload.symbols}


@router.get("")
async def list_watchlists(db: AsyncSession = Depends(get_db)):
    rows = (await db.execute(select(Watchlist))).scalars().all()
    return rows
