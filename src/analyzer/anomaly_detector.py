import math
from dataclasses import dataclass
from typing import List


@dataclass
class AnomalyResult:
    """Result of rolling z-score telemetry anomaly evaluation."""

    is_anomaly: bool
    z_score: float
    baseline_mean: float
    current_value: float
    severity: str


def detect_rate_anomaly(
    baseline_samples: List[float], current_value: float, z_threshold: float = 3.0
) -> AnomalyResult:
    """Detect statistical spikes against rolling baseline error-rate samples."""
    if not baseline_samples:
        raise ValueError("baseline_samples must contain at least one observation")

    mean = sum(baseline_samples) / len(baseline_samples)
    variance = sum((x - mean) ** 2 for x in baseline_samples) / len(baseline_samples)
    std_dev = math.sqrt(variance)

    if std_dev == 0.0:
        z_score = float("inf") if current_value > mean else 0.0
    else:
        z_score = (current_value - mean) / std_dev

    is_anomaly = z_score >= z_threshold
    severity = "CRITICAL" if z_score >= 5.0 else ("HIGH" if is_anomaly else "NORMAL")
    return AnomalyResult(
        is_anomaly=is_anomaly,
        z_score=round(z_score, 2) if math.isfinite(z_score) else 99.0,
        baseline_mean=round(mean, 2),
        current_value=current_value,
        severity=severity,
    )
