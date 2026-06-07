from pathlib import Path
from fastapi import APIRouter
from backend.utils.config import get_settings

router = APIRouter(prefix="/screenshots", tags=["screenshots"])


@router.get("")
async def list_screenshots():
    path = Path(get_settings().screenshot_dir)
    path.mkdir(parents=True, exist_ok=True)
    return [{"file": item.name, "url": f"/screenshots/{item.name}"} for item in path.glob("*.png")]
