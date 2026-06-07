from collections.abc import Callable
import pandas as pd
from backend.models.schemas import PatternDetection

Detector = Callable[[pd.DataFrame, str, str], list[PatternDetection]]
