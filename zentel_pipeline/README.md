# Zentel Network SLA Analysis

## Project Summary

This project processes and analyzes ticket data to monitor service-level agreements (SLAs) and operator performance. It includes ETL routines to clean and enrich raw ticket data, SLA calculations to assess response and resolution compliance, and performance ranking of operators and managers. The goal is to provide actionable insights into ticket handling efficiency and escalation risk.

---

## How to Run

1. **Install requirements**:

```bash
pip install -r requirements.txt
```

2. **Run the main script**:

```bash
python main.py
```

This will execute the ETL pipeline, calculate SLAs, and generate the enriched datasets for analysis.

---

## Explanation of Results & Approach

* **ETL (clean_tickets and enrich_tickets)**: Standardizes datetime fields, fills missing values, and joins ticket data with channel information.
* **SLA Calculations**: Computes response and resolution times, flags SLA passes, assigns resolution categories, and identifies escalations.
* **Ranking**: Aggregates operator and manager performance metrics, ranks based on tickets resolved and average resolution time, and assigns performance buckets (`High`, `Medium`, `Low`).

The output is a clean, enriched dataset with SLA flags and performance rankings that can be further analyzed or visualized.

---

## Tests

Tests are written with `pytest` and cover ETL, SLA, and ranking logic.

1. **Run all tests**:

```bash
pytest
```

2. **Run a specific test file**:

```bash
pytest tests/test_etl.py
```

