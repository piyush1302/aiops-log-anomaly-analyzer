from typing import Dict, List

SEVERITY_ORDER = {"DEBUG": 10, "INFO": 20, "WARNING": 30, "ERROR": 40, "CRITICAL": 50}


def filter_logs_with_dcr(
    records: List[Dict],
    drop_paths: List[str] | None = None,
    min_severity: str = "WARNING",
) -> List[Dict]:
    """Filter noisy health-probe and low-severity events prior to Log Analytics ingestion."""
    ignored = set(drop_paths or ["/healthz", "/readyz", "/metrics"])
    threshold = SEVERITY_ORDER.get(min_severity.upper(), 30)
    kept: List[Dict] = []

    for rec in records:
        status = int(rec.get("status", 200))
        path = str(rec.get("path", ""))
        sev_rank = SEVERITY_ORDER.get(str(rec.get("severity", "INFO")).upper(), 20)

        if status >= 500 or (path not in ignored and sev_rank >= threshold):
            kept.append(rec)

    return kept
