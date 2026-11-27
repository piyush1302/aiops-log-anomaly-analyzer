# AIOps Log Anomaly Analyzer & FinOps DCR Engine

Intelligent **cloud telemetry & log anomaly detection engine** for **Azure Monitor (Log Analytics / AMA DCR), Dynatrace, and Datadog**—combining **FinOps Data Collection Rule (DCR) noise filtering** with **z-score baseline spike detection** and automated **Microsoft Teams / Slack / PagerDuty** Action Group formatting.

## Architecture

```mermaid
flowchart LR
    Logs["Raw Cloud Telemetry<br/>Azure Monitor | Dynatrace | Datadog"] --> DCR["FinOps DCR Filter<br/>Drop Health Probes & Debug Noise"]
    DCR --> DET["AIOps Z-Score<br/>Anomaly Detector"]
    DET --> ROUTE["Action Group Router<br/>Teams | Slack | PagerDuty"]
```

## Capabilities

- **FinOps Log Ingestion Tuning:** Filters repetitive `200 OK` health checks and debug chatter before Log Analytics ingestion, cutting log volume & spend.
- **Statistical Anomaly Detection:** Computes rolling baseline mean/standard deviation across error rates and flags anomalies with severity & z-score confidence.
- **Multi-Channel Alert Routing:** Generates structured incident payloads for Microsoft Teams Adaptive Cards, Slack webhooks, and PagerDuty Events v2.

## Quickstart

```bash
pip install -e ".[dev]"
pytest -v
```
