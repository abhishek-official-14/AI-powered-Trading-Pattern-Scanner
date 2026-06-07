from fastapi import APIRouter, HTTPException

router = APIRouter(prefix="/patterns", tags=["patterns"])
PATTERNS = [
    {"id": i + 1, "name": name, "category": category, "description": description}
    for i, (name, category, description) in enumerate([
        ("Head and Shoulders", "Reversal", "Three-peak bearish reversal with a broken neckline."), ("Inverse Head and Shoulders", "Reversal", "Three-trough bullish reversal with neckline recovery."), ("Double Top", "Reversal", "Two failed tests of resistance."), ("Double Bottom", "Reversal", "Two defended support tests."), ("Triple Top", "Reversal", "Three resistance rejections."), ("Triple Bottom", "Reversal", "Three support defenses."), ("Rounding Bottom", "Reversal", "Long accumulation curve into recovery."), ("Bull Flag", "Continuation", "Strong advance followed by controlled descending channel."), ("Bear Flag", "Continuation", "Strong decline followed by controlled rising channel."), ("Bull Pennant", "Continuation", "Bullish impulse with converging consolidation."), ("Bear Pennant", "Continuation", "Bearish impulse with converging consolidation."), ("Ascending Triangle", "Triangle", "Flat resistance and rising lows."), ("Descending Triangle", "Triangle", "Flat support and falling highs."), ("Symmetrical Triangle", "Triangle", "Converging highs and lows."), ("Rising Channel", "Channel", "Parallel upward support and resistance."), ("Falling Channel", "Channel", "Parallel downward support and resistance."), ("Cup and Handle", "Advanced", "Rounded cup with shallow handle."), ("Rectangle", "Advanced", "Range-bound consolidation."), ("Wedge", "Advanced", "Converging trendlines in same direction."), ("Diamond", "Advanced", "Broadening then narrowing volatility."),
    ])
]


@router.get("")
async def list_patterns():
    return PATTERNS


@router.get("/{pattern_id}")
async def get_pattern(pattern_id: int):
    for pattern in PATTERNS:
        if pattern["id"] == pattern_id:
            return pattern
    raise HTTPException(status_code=404, detail="Pattern not found")
