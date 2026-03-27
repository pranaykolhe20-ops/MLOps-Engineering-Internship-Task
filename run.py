import argparse
import pandas as pd
import numpy as np
import yaml
import json
import logging
import time
import sys

def setup_logging(log_file):
    logging.basicConfig(
        filename=log_file,
        level=logging.INFO,
        format="%(asctime)s - %(levelname)s - %(message)s"
    )

def write_error(output_path, version, message):
    error_output = {
        "version": version,
        "status": "error",
        "error_message": message
    }
    with open(output_path, "w") as f:
        json.dump(error_output, f, indent=2)

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--input", required=True)
    parser.add_argument("--config", required=True)
    parser.add_argument("--output", required=True)
    parser.add_argument("--log-file", required=True)

    args = parser.parse_args()

    setup_logging(args.log_file)
    logging.info("Job started")

    start_time = time.time()

    try:
        # Load config
        with open(args.config, "r") as f:
            config = yaml.safe_load(f)

        seed = config["seed"]
        window = config["window"]
        version = config["version"]

        np.random.seed(seed)

        logging.info(f"Config loaded: seed={seed}, window={window}, version={version}")

        # Load data
        df = pd.read_csv(args.input)

        if df.empty:
            raise ValueError("CSV file is empty")

        if "close" not in df.columns:
            raise ValueError("Missing 'close' column")

        logging.info(f"Rows loaded: {len(df)}")

        # Rolling mean
        df["rolling_mean"] = df["close"].rolling(window=window).mean()

        # Signal
        df["signal"] = (df["close"] > df["rolling_mean"]).astype(int)

        # Metrics
        rows_processed = len(df)
        signal_rate = df["signal"].mean()

        latency_ms = int((time.time() - start_time) * 1000)

        output = {
            "version": version,
            "rows_processed": rows_processed,
            "metric": "signal_rate",
            "value": round(signal_rate, 4),
            "latency_ms": latency_ms,
            "seed": seed,
            "status": "success"
        }

        # Write output
        with open(args.output, "w") as f:
            json.dump(output, f, indent=2)

        logging.info(f"Metrics: {output}")
        logging.info("Job completed successfully")

        print(json.dumps(output, indent=2))
        sys.exit(0)

    except Exception as e:
        logging.error(str(e))
        write_error(args.output, "v1", str(e))
        print(f"Error: {str(e)}")
        sys.exit(1)

if __name__ == "__main__":
    main()