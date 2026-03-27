# MLOps Batch Pipeline Task

## Overview

This project implements a minimal MLOps-style batch pipeline that processes OHLCV data to generate trading signals using a rolling mean strategy.

---

## Features

* Deterministic runs using configurable seed
* YAML-based configuration
* Structured logging
* Machine-readable metrics output
* Dockerized for reproducibility

---

## Dataset

Since no dataset was provided, a synthetic OHLCV dataset (10,000 rows) was generated using NumPy with a fixed random seed.

---

## How to Run Locally

```bash
python run.py --input data.csv --config config.yaml --output metrics.json --log-file run.log
```

---

## Run with Docker

```bash
docker build -t mlops-task .
docker run --rm mlops-task
```

---

## Output (metrics.json)

```json
{
  "version": "v1",
  "rows_processed": 10000,
  "metric": "signal_rate",
  "value": 0.4990,
  "latency_ms": 127,
  "seed": 42,
  "status": "success"
}
```

---

## Design Decisions

* Rolling mean computed using configurable window
* Initial NaN rows are excluded for consistency
* Errors are handled gracefully and written to metrics.json
* Logging captures full pipeline execution

---

## Reproducibility

All runs are deterministic due to fixed random seed in config.
