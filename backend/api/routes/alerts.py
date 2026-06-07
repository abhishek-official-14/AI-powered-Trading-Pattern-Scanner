from fastapi import APIRouter, Depends
from sqlalchemy import insert, select
from sqlalchemy.ext.asyncio import AsyncSession
from backend.database.base import Alert
from backend.database.session import get_db
from backend.models.schemas import AlertCreate

router = APIRouter(prefix="/alerts", tags=["alerts"])


@router.post("")
async def create_alert(payload: AlertCreate, db: AsyncSession = Depends(get_db)):
    result = await db.execute(insert(Alert).values(symbol=payload.symbol, pattern=payload.pattern, min_confidence=payload.min_confidence, channels=payload.channels).returning(Alert.id))
    await db.commit()
    return {"id": result.scalar_one(), **payload.model_dump()}


@router.get("")
async def list_alerts(db: AsyncSession = Depends(get_db)):
    return (await db.execute(select(Alert))).scalars().all()
