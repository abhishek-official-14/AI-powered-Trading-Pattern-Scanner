from backend.scanner.scoring.confidence import ScoreInputs, confidence_score


def test_confidence_score_weights():
    score = confidence_score(ScoreInputs(shape_match=1, volume_confirmation=True, breakout_confirmation=True, trend_context=1, pattern_completion=1))
    assert score == 100


def test_confidence_score_bounds():
    score = confidence_score(ScoreInputs(shape_match=2, volume_confirmation=True, breakout_confirmation=True, trend_context=2, pattern_completion=2))
    assert score == 100
