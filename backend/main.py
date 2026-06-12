import asyncio
from backend.services.market_data import download_nifty_lists

from pathlib import Path
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles
from backend.api.routes import alerts, patterns, scanner, screenshots, watchlists
from backend.api.websocket.live import router as websocket_router
from backend.database.base import Base
from backend.database.session import engine
from backend.utils.config import get_settings

settings = get_settings()
app = FastAPI(title=settings.app_name, version="1.0.0")
app.add_middleware(CORSMiddleware, allow_origins=settings.cors_origins, allow_credentials=True, allow_methods=["*"], allow_headers=["*"])

app.include_router(scanner.router, prefix=settings.api_prefix)
app.include_router(patterns.router, prefix=settings.api_prefix)
app.include_router(watchlists.router, prefix=settings.api_prefix)
app.include_router(alerts.router, prefix=settings.api_prefix)
app.include_router(screenshots.router, prefix=settings.api_prefix)
app.include_router(websocket_router)
Path(settings.screenshot_dir).mkdir(parents=True, exist_ok=True)
app.mount("/screenshots", StaticFiles(directory=settings.screenshot_dir), name="screenshots")


# @app.on_event("startup")
# async def startup():
#     async with engine.begin() as conn:
#         await conn.run_sync(Base.metadata.create_all)


@app.on_event("startup")
async def startup():

    print("Updating NIFTY lists...")

    try:
        await asyncio.to_thread(
            download_nifty_lists
        )

        print("NIFTY lists updated")

    except Exception as e:

        print(
            f"NIFTY update failed: {e}"
        )

    async with engine.begin() as conn:
        await conn.run_sync(
            Base.metadata.create_all
        )


@app.get("/health")
async def health():
    return {"status": "ok", "service": settings.app_name}
