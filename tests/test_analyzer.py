from analyzer.anomaly_detector import detect_rate_anomaly
from analyzer.dcr_filter import filter_logs_with_dcr


def test_dcr_filter_drops_health_probes_and_keeps_5xx() -> None:
    logs = [
        {"path": "/healthz", "severity": "INFO", "status": 200},
        {"path": "/api/orders", "severity": "ERROR", "status": 502},
        {"path": "/api/items", "severity": "DEBUG", "status": 200},
    ]
    filtered = filter_logs_with_dcr(logs)
    assert len(filtered) == 1
    assert filtered[0]["path"] == "/api/orders"


def test_detects_error_spike_anomaly() -> None:
    result = detect_rate_anomaly([1.0, 1.2, 0.9, 1.1, 1.0], current_value=8.5)
    assert result.is_anomaly is True
    assert result.severity == "CRITICAL"


def test_normal_rate_not_flagged() -> None:
    result = detect_rate_anomaly([1.0, 1.2, 0.9, 1.1, 1.0], current_value=1.15)
    assert result.is_anomaly is False
    assert result.severity == "NORMAL"
