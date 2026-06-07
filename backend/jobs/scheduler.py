from apscheduler.schedulers.asyncio import AsyncIOScheduler
from backend.models.schemas import ScannerQuery
from backend.scanner.engine.scanner import ScannerEngine

scheduler = AsyncIOScheduler()
engine = ScannerEngine()


async def run_default_scan() -> None:
    await engine.scan(ScannerQuery())


def start_scheduler() -> None:
    if scheduler.running:
        return
    scheduler.add_job(run_default_scan, "interval", minutes=5, id="default_scan", replace_existing=True)
    scheduler.start()
