from backend.models.schemas import PatternDetection


class AlertDispatcher:
    async def dispatch_for_detection(self, detection: PatternDetection) -> list[str]:
        reasons = []
        if detection.confidence >= 85:
            reasons.append("high_confidence")
        if detection.breakout:
            reasons.append("breakout")
        if detection.volume_confirmation:
            reasons.append("volume_spike")
        if detection.pattern:
            reasons.append("new_pattern")
        return reasons
