# import asyncio
# import time
# from sqlalchemy import insert
# from sqlalchemy.ext.asyncio import AsyncSession

# from backend.database.base import PatternDetectionRecord, ScanHistory
# from backend.models.schemas import PatternDetection, ScannerQuery
# from backend.scanner.indicators.technical import normalize_ohlcv
# from backend.scanner.patterns.detectors import ALL_DETECTORS
# from backend.scanner.screenshots.renderer import render_chart_screenshot
# from backend.services.market_data import (
#     fetch_ohlcv_cached,
#     universe_symbols,
# )


# class ScannerEngine:
#     def __init__(self, max_concurrency: int = 8):
#         self.semaphore = asyncio.Semaphore(max_concurrency)

#     async def scan_symbol(
#         self,
#         symbol: str,
#         market: str,
#         timeframe: str,
#         min_confidence: float = 60,
#     ) -> list[PatternDetection]:

#         async with self.semaphore:

#             try:
#                 data = await asyncio.to_thread(
#                     fetch_ohlcv_cached,
#                     symbol,
#                     market,
#                     timeframe,
#                 )

#                 data = normalize_ohlcv(data)

#                 if data.empty:
#                     return []

#             except Exception as e:
#                 print(f"Data fetch failed for {symbol}: {e}")
#                 return []

#             detections: list[PatternDetection] = []

#             for detector in ALL_DETECTORS:

#                 try:
#                     results = detector(
#                         data,
#                         symbol,
#                         timeframe,
#                     )

#                     for detection in results:

#                         if detection.confidence < min_confidence:
#                             continue

#                         try:
#                             detection.screenshot_url = (
#                                 await asyncio.to_thread(
#                                     render_chart_screenshot,
#                                     data,
#                                     detection,
#                                 )
#                             )
#                         except Exception:
#                             detection.screenshot_url = None

#                         detections.append(detection)

#                 except Exception as e:
#                     print(
#                         f"Detector failed: "
#                         f"{detector.__name__} "
#                         f"for {symbol}: {e}"
#                     )

#             return sorted(
#                 detections,
#                 key=lambda d: d.confidence,
#                 reverse=True,
#             )

#     async def scan(
#         self,
#         query: ScannerQuery,
#         db: AsyncSession | None = None,
#     ) -> list[PatternDetection]:

#         started = time.perf_counter()

#         symbols = (
#             query.symbols
#             if query.symbols
#             else universe_symbols(query.universe)
#         )

#         batches = await asyncio.gather(
#             *(
#                 self.scan_symbol(
#                     symbol,
#                     query.market.value,
#                     query.timeframe.value,
#                     query.min_confidence,
#                 )
#                 for symbol in symbols
#             )
#         )

#         detections = [
#             item
#             for batch in batches
#             for item in batch
#         ]

#         if db:

#             for d in detections:

#                 await db.execute(
#                     insert(
#                         PatternDetectionRecord
#                     ).values(
#                         symbol=d.symbol,
#                         pattern=d.pattern,
#                         timeframe=d.timeframe,
#                         confidence=d.confidence,
#                         breakout=d.breakout,
#                         volume_confirmation=d.volume_confirmation,
#                         direction=d.direction,
#                         support=d.support,
#                         resistance=d.resistance,
#                         detected_at=d.detected_at,
#                         metadata_json={
#                             "screenshot_url":
#                             d.screenshot_url
#                         },
#                     )
#                 )

#             await db.execute(
#                 insert(ScanHistory).values(
#                     market=query.market.value,
#                     universe=query.universe,
#                     timeframe=query.timeframe.value,
#                     symbols_scanned=len(symbols),
#                     detections_found=len(detections),
#                     duration_ms=int(
#                         (time.perf_counter() - started)
#                         * 1000
#                     ),
#                 )
#             )

#             await db.commit()

#         return detections





















# import asyncio
# import time

# from sqlalchemy import insert
# from sqlalchemy.ext.asyncio import AsyncSession

# from backend.database.base import PatternDetectionRecord, ScanHistory
# from backend.models.schemas import PatternDetection, ScannerQuery
# from backend.scanner.indicators.technical import normalize_ohlcv
# from backend.scanner.patterns.detectors import ALL_DETECTORS
# from backend.scanner.screenshots.renderer import render_chart_screenshot
# from backend.scanner.signals.enricher import enrich_detection
# from backend.services.market_data import fetch_ohlcv_cached, universe_symbols


# class ScannerEngine:
#     def __init__(self, max_concurrency: int = 8):
#         self.semaphore = asyncio.Semaphore(max_concurrency)

#     async def scan_symbol(
#         self,
#         symbol: str,
#         market: str,
#         timeframe: str,
#         min_confidence: float = 60,
#     ) -> list[PatternDetection]:
#         async with self.semaphore:
#             try:
#                 data = await asyncio.to_thread(
#                     fetch_ohlcv_cached,
#                     symbol,
#                     market,
#                     timeframe,
#                 )
#                 data = normalize_ohlcv(data)

#                 if data.empty:
#                     return []
#             except Exception as e:
#                 print(f"Data fetch failed for {symbol}: {e}")
#                 return []

#             detections: list[PatternDetection] = []

#             for detector in ALL_DETECTORS:
#                 try:
#                     results = detector(data, symbol, timeframe)

#                     for detection in results:
#                         if detection.confidence < min_confidence:
#                             continue

#                         detection = enrich_detection(data, detection)

#                         try:
#                             detection.screenshot_url = await asyncio.to_thread(
#                                 render_chart_screenshot,
#                                 data,
#                                 detection,
#                             )
#                         except Exception as e:
#                             print(f"Screenshot Error: {e}")
#                             detection.screenshot_url = None

#                         detections.append(detection)

#                 except Exception as e:
#                     print(f"Detector failed: {detector.__name__} for {symbol}: {e}")

#             return sorted(detections, key=lambda d: d.confidence, reverse=True)

#     async def scan(self, query: ScannerQuery, db: AsyncSession | None = None) -> list[PatternDetection]:
#         started = time.perf_counter()
#         symbols = query.symbols or universe_symbols(query.universe)

#         batches = await asyncio.gather(
#             *(
#                 self.scan_symbol(
#                     symbol,
#                     query.market.value,
#                     query.timeframe.value,
#                     query.min_confidence,
#                 )
#                 for symbol in symbols
#             )
#         )

#         detections = [item for batch in batches for item in batch]

#         if db:
#             for d in detections:
#                 await db.execute(
#                     insert(PatternDetectionRecord).values(
#                         symbol=d.symbol,
#                         pattern=d.pattern,
#                         timeframe=d.timeframe,
#                         confidence=d.confidence,
#                         breakout=d.breakout,
#                         volume_confirmation=d.volume_confirmation,
#                         direction=d.direction,
#                         support=d.support,
#                         resistance=d.resistance,
#                         detected_at=d.detected_at,
#                         metadata_json={
#                             "screenshot_url": d.screenshot_url,
#                             "signal": d.signal,
#                             "signal_strength": d.signal_strength,
#                             "entry": d.entry,
#                             "stoploss": d.stoploss,
#                             "target1": d.target1,
#                             "target2": d.target2,
#                             "risk_reward": d.risk_reward,
#                             "trend": d.trend,
#                             "rsi": d.rsi,
#                             "rsi_signal": d.rsi_signal,
#                             "macd_signal": d.macd_signal,
#                             "final_score": d.final_score,
#                             "volume_strength": d.volume_strength,
#                             "volume_change_percent": d.volume_change_percent,
#                         },
#                     )
#                 )

#             await db.execute(
#                 insert(ScanHistory).values(
#                     market=query.market.value,
#                     universe=query.universe,
#                     timeframe=query.timeframe.value,
#                     symbols_scanned=len(symbols),
#                     detections_found=len(detections),
#                     duration_ms=int((time.perf_counter() - started) * 1000),
#                 )
#             )
#             await db.commit()

#         return detections

















# import asyncio
# import time

# from sqlalchemy import insert
# from sqlalchemy.ext.asyncio import AsyncSession

# from backend.database.base import (
#     PatternDetectionRecord,
#     ScanHistory,
# )
# from backend.models.schemas import (
#     PatternDetection,
#     ScannerQuery,
# )
# from backend.scanner.indicators.technical import (
#     normalize_ohlcv,
# )
# from backend.scanner.patterns.detectors import (
#     ALL_DETECTORS,
# )
# from backend.scanner.screenshots.renderer import (
#     render_chart_screenshot,
# )
# from backend.scanner.signals.enricher import (
#     enrich_detection,
# )
# from backend.services.market_data import (
#     fetch_ohlcv_cached,
#     universe_symbols,
# )


# class ScannerEngine:
#     def __init__(
#         self,
#         max_concurrency: int = 15,
#     ):
#         self.semaphore = asyncio.Semaphore(
#             max_concurrency
#         )

#     async def scan_symbol(
#         self,
#         symbol: str,
#         market: str,
#         timeframe: str,
#         min_confidence: float = 60,
#     ) -> list[PatternDetection]:

#         async with self.semaphore:

#             try:

#                 data = await asyncio.to_thread(
#                     fetch_ohlcv_cached,
#                     symbol,
#                     market,
#                     timeframe,
#                 )

#                 data = normalize_ohlcv(data)

#                 if data.empty:
#                     return []

#             except Exception as e:

#                 print(
#                     f"Data fetch failed for "
#                     f"{symbol}: {e}"
#                 )

#                 return []

#             detections: list[
#                 PatternDetection
#             ] = []

#             for detector in ALL_DETECTORS:

#                 try:

#                     results = detector(
#                         data,
#                         symbol,
#                         timeframe,
#                     )

#                     for detection in results:

#                         if (
#                             detection.confidence
#                             < min_confidence
#                         ):
#                             continue

#                         detection = (
#                             enrich_detection(
#                                 data,
#                                 detection,
#                             )
#                         )

#                         try:

#                             detection.screenshot_url = (
#                                 await asyncio.to_thread(
#                                     render_chart_screenshot,
#                                     data,
#                                     detection,
#                                 )
#                             )

#                         except Exception as e:

#                             print(
#                                 f"Screenshot Error: {e}"
#                             )

#                             detection.screenshot_url = (
#                                 None
#                             )

#                         detections.append(
#                             detection
#                         )

#                 except Exception as e:

#                     print(
#                         f"Detector failed: "
#                         f"{detector.__name__} "
#                         f"for {symbol}: {e}"
#                     )

#             return sorted(
#                 detections,
#                 key=lambda d: (
#                     getattr(
#                         d,
#                         "final_score",
#                         0,
#                     ),
#                     getattr(
#                         d,
#                         "probability",
#                         0,
#                     ),
#                     d.confidence,
#                 ),
#                 reverse=True,
#             )

#     async def scan(
#         self,
#         query: ScannerQuery,
#         db: AsyncSession | None = None,
#     ) -> list[PatternDetection]:

#         started = time.perf_counter()

#         symbols = (
#             query.symbols
#             or universe_symbols(
#                 query.universe
#             )
#         )

#         batches = await asyncio.gather(
#             *(
#                 self.scan_symbol(
#                     symbol,
#                     query.market.value,
#                     query.timeframe.value,
#                     query.min_confidence,
#                 )
#                 for symbol in symbols
#             )
#         )

#         detections = [
#             item
#             for batch in batches
#             for item in batch
#         ]

#         signal_priority = {
#             "STRONG BUY": 5,
#             "BUY": 4,
#             "NEUTRAL": 3,
#             "SELL": 2,
#             "STRONG SELL": 1,
#         }

#         detections = sorted(
#             detections,
#             key=lambda d: (
#                 signal_priority.get(
#                     getattr(
#                         d,
#                         "signal",
#                         "NEUTRAL",
#                     ),
#                     0,
#                 ),
#                 getattr(
#                     d,
#                     "final_score",
#                     0,
#                 ),
#                 getattr(
#                     d,
#                     "probability",
#                     0,
#                 ),
#                 d.confidence,
#             ),
#             reverse=True,
#         )

#         if db:

#             for d in detections:

#                 await db.execute(
#                     insert(
#                         PatternDetectionRecord
#                     ).values(
#                         symbol=d.symbol,
#                         pattern=d.pattern,
#                         timeframe=d.timeframe,
#                         confidence=d.confidence,
#                         breakout=d.breakout,
#                         volume_confirmation=d.volume_confirmation,
#                         direction=d.direction,
#                         support=d.support,
#                         resistance=d.resistance,
#                         detected_at=d.detected_at,
#                         metadata_json={
#                             "screenshot_url":
#                                 d.screenshot_url,

#                             "signal":
#                                 d.signal,

#                             "signal_strength":
#                                 d.signal_strength,

#                             "entry":
#                                 d.entry,

#                             "stoploss":
#                                 d.stoploss,

#                             "target1":
#                                 d.target1,

#                             "target2":
#                                 d.target2,

#                             "risk_reward":
#                                 d.risk_reward,

#                             "trend":
#                                 d.trend,

#                             "rsi":
#                                 d.rsi,

#                             "rsi_signal":
#                                 d.rsi_signal,

#                             "macd_signal":
#                                 d.macd_signal,

#                             "final_score":
#                                 d.final_score,

#                             "volume_strength":
#                                 d.volume_strength,

#                             "volume_change_percent":
#                                 d.volume_change_percent,

#                             "mtf_alignment":
#                                 d.mtf_alignment,

#                             "trend_1h":
#                                 d.trend_1h,

#                             "trend_4h":
#                                 d.trend_4h,

#                             "trend_1d":
#                                 d.trend_1d,
#                         },
#                     )
#                 )

#             await db.execute(
#                 insert(
#                     ScanHistory
#                 ).values(
#                     market=query.market.value,
#                     universe=query.universe,
#                     timeframe=query.timeframe.value,
#                     symbols_scanned=len(
#                         symbols
#                     ),
#                     detections_found=len(
#                         detections
#                     ),
#                     duration_ms=int(
#                         (
#                             time.perf_counter()
#                             - started
#                         )
#                         * 1000
#                     ),
#                 )
#             )

#             await db.commit()

#         return detections















import asyncio
import time

from sqlalchemy import insert
from sqlalchemy.ext.asyncio import AsyncSession

from backend.database.base import (
    PatternDetectionRecord,
    ScanHistory,
)
from backend.models.schemas import (
    PatternDetection,
    ScannerQuery,
)
from backend.scanner.indicators.technical import (
    normalize_ohlcv,
)
from backend.scanner.patterns.detectors import (
    ALL_DETECTORS,
)
from backend.scanner.screenshots.renderer import (
    render_chart_screenshot,
)
from backend.scanner.signals.enricher import (
    enrich_detection,
)
from backend.services.market_data import (
    fetch_ohlcv_cached,
    universe_symbols,
)


class ScannerEngine:
    def __init__(
        self,
        max_concurrency: int = 15,
    ):
        self.semaphore = asyncio.Semaphore(
            max_concurrency
        )

    async def scan_symbol(
        self,
        symbol: str,
        market: str,
        timeframe: str,
        min_confidence: float = 60,
    ) -> list[PatternDetection]:

        async with self.semaphore:

            try:
                data = await asyncio.to_thread(
                    fetch_ohlcv_cached,
                    symbol,
                    market,
                    timeframe,
                )

                data = normalize_ohlcv(data)

                if data.empty:
                    return []

            except Exception as e:
                print(
                    f"Data fetch failed for {symbol}: {e}"
                )
                return []

            detections: list[PatternDetection] = []

            for detector in ALL_DETECTORS:

                try:
                    results = detector(
                        data,
                        symbol,
                        timeframe,
                    )

                    for detection in results:

                        if (
                            detection.confidence
                            < min_confidence
                        ):
                            continue

                        detection = enrich_detection(
                            data,
                            detection,
                        )

                        try:
                            detection.screenshot_url = (
                                await asyncio.to_thread(
                                    render_chart_screenshot,
                                    data,
                                    detection,
                                )
                            )
                        except Exception as e:
                            print(
                                f"Screenshot Error: {e}"
                            )
                            detection.screenshot_url = None

                        detections.append(
                            detection
                        )

                except Exception as e:
                    print(
                        f"Detector failed: {detector.__name__} "
                        f"for {symbol}: {e}"
                    )

            return sorted(
                detections,
                key=lambda d: (
                    getattr(
                        d,
                        "final_score",
                        0,
                    ),
                    getattr(
                        d,
                        "probability",
                        0,
                    ),
                    d.confidence,
                ),
                reverse=True,
            )

    async def scan(
        self,
        query: ScannerQuery,
        db: AsyncSession | None = None,
    ) -> list[PatternDetection]:

        started = time.perf_counter()

        symbols = (
            query.symbols
            or universe_symbols(
                query.universe
            )
        )

        batches = await asyncio.gather(
            *(
                self.scan_symbol(
                    symbol,
                    query.market.value,
                    query.timeframe.value,
                    query.min_confidence,
                )
                for symbol in symbols
            )
        )

        detections = [
            item
            for batch in batches
            for item in batch
        ]

        # ==========================
        # REMOVE DUPLICATE PATTERNS
        # Keep only the highest-score row
        # for same symbol + pattern + timeframe
        # ==========================
        unique_patterns: dict[
            tuple[str, str, str],
            PatternDetection,
        ] = {}

        for d in detections:
            key = (
                d.symbol,
                d.pattern,
                d.timeframe,
            )

            if key not in unique_patterns:
                unique_patterns[key] = d

            elif (
                getattr(
                    d,
                    "final_score",
                    0,
                )
                >
                getattr(
                    unique_patterns[key],
                    "final_score",
                    0,
                )
            ):
                unique_patterns[key] = d

        detections = list(
            unique_patterns.values()
        )

        signal_priority = {
            "STRONG BUY": 5,
            "BUY": 4,
            "NEUTRAL": 3,
            "SELL": 2,
            "STRONG SELL": 1,
        }

        detections = sorted(
            detections,
            key=lambda d: (
                signal_priority.get(
                    getattr(
                        d,
                        "signal",
                        "NEUTRAL",
                    ),
                    0,
                ),
                getattr(
                    d,
                    "final_score",
                    0,
                ),
                getattr(
                    d,
                    "probability",
                    0,
                ),
                d.confidence,
            ),
            reverse=True,
        )

        if db:

            for d in detections:
                await db.execute(
                    insert(
                        PatternDetectionRecord
                    ).values(
                        symbol=d.symbol,
                        pattern=d.pattern,
                        timeframe=d.timeframe,
                        confidence=d.confidence,
                        breakout=d.breakout,
                        volume_confirmation=d.volume_confirmation,
                        direction=d.direction,
                        support=d.support,
                        resistance=d.resistance,
                        detected_at=d.detected_at,
                        metadata_json={
                            "screenshot_url":
                                d.screenshot_url,

                            "signal":
                                d.signal,

                            "signal_strength":
                                d.signal_strength,

                            "entry":
                                d.entry,

                            "stoploss":
                                d.stoploss,

                            "target1":
                                d.target1,

                            "target2":
                                d.target2,

                            "risk_reward":
                                d.risk_reward,

                            "trend":
                                d.trend,

                            "rsi":
                                d.rsi,

                            "rsi_signal":
                                d.rsi_signal,

                            "macd_signal":
                                d.macd_signal,

                            "final_score":
                                d.final_score,

                            "volume_strength":
                                d.volume_strength,

                            "volume_change_percent":
                                d.volume_change_percent,

                            "mtf_alignment":
                                d.mtf_alignment,

                            "trend_1h":
                                d.trend_1h,

                            "trend_4h":
                                d.trend_4h,

                            "trend_1d":
                                d.trend_1d,
                        },
                    )
                )

            await db.execute(
                insert(
                    ScanHistory
                ).values(
                    market=query.market.value,
                    universe=query.universe,
                    timeframe=query.timeframe.value,
                    symbols_scanned=len(
                        symbols
                    ),
                    detections_found=len(
                        detections
                    ),
                    duration_ms=int(
                        (
                            time.perf_counter()
                            - started
                        )
                        * 1000
                    ),
                )
            )

            await db.commit()

        return detections