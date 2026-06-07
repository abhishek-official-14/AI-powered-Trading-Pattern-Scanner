import pytest

pd = pytest.importorskip("pandas")
from backend.scanner.patterns.detectors import detect_double_top


def test_double_top_detector_returns_contract():
    rows = []
    for i in range(80):
        base = 100 + i * 0.05
        if i in (45, 65):
            high = 120
        else:
            high = base + 2
        rows.append({"open": base, "high": high, "low": base - 2, "close": base, "volume": 1000 + i})
    data = pd.DataFrame(rows)
    detections = detect_double_top(data, "TEST", "1D")
    assert detections
    assert detections[0].pattern == "Double Top"
    assert detections[0].symbol == "TEST"
