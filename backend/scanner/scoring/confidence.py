# from dataclasses import dataclass


# @dataclass(frozen=True)
# class ScoreInputs:
#     shape_match: float
#     volume_confirmation: bool
#     breakout_confirmation: bool
#     trend_context: float
#     pattern_completion: float


# def confidence_score(inputs: ScoreInputs) -> float:
#     weighted = (
#         inputs.shape_match * 40
#         + (1.0 if inputs.volume_confirmation else 0.0) * 20
#         + (1.0 if inputs.breakout_confirmation else 0.0) * 20
#         + inputs.trend_context * 10
#         + inputs.pattern_completion * 10
#     )
#     return round(max(0.0, min(100.0, weighted)), 2)











from dataclasses import dataclass


@dataclass(frozen=True)
class ScoreInputs:
    shape_match: float
    volume_confirmation: bool
    breakout_confirmation: bool
    trend_context: float
    pattern_completion: float

    rsi_score: float = 0.5
    macd_score: float = 0.5
    mtf_score: float = 0.5


def confidence_score(
    inputs: ScoreInputs,
) -> float:

    score = 0.0

    score += inputs.shape_match * 30

    score += (
        12
        if inputs.volume_confirmation
        else 4
    )

    score += (
        18
        if inputs.breakout_confirmation
        else 6
    )

    score += inputs.trend_context * 12

    score += (
        inputs.pattern_completion
        * 8
    )

    score += inputs.rsi_score * 8

    score += inputs.macd_score * 6

    score += inputs.mtf_score * 6

    return round(
        max(
            0.0,
            min(
                100.0,
                score,
            ),
        ),
        2,
    )