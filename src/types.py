from dataclasses import dataclass, field
from typing import Optional


@dataclass
class Forecast:
    date: str
    temp_c: float
    precipitation_mm: float
    snow_accumulation_cm: float


@dataclass
class ConditionsReport:
    resort: str
    timestamp: str
    snow_depth_top_cm: Optional[str] = None
    snow_depth_base_cm: Optional[str] = None
    fresh_snow_cm: Optional[str] = None
    last_snowfall: Optional[str] = None
    forecast: list[Forecast] = field(default_factory=list)
