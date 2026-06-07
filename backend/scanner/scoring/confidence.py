from dataclasses import dataclass


@dataclass(frozen=True)
class ScoreInputs:
    shape_match: float
    volume_confirmation: bool
    breakout_confirmation: bool
    trend_context: float
    pattern_completion: float


def confidence_score(inputs: ScoreInputs) -> float:
    weighted = (
        inputs.shape_match * 40
        + (1.0 if inputs.volume_confirmation else 0.0) * 20
        + (1.0 if inputs.breakout_confirmation else 0.0) * 20
        + inputs.trend_context * 10
        + inputs.pattern_completion * 10
    )
    return round(max(0.0, min(100.0, weighted)), 2)
