import csv
import logging
import json
import pathlib
import sys

logger = logging.getLogger(__name__)

def load_sample_data(data_path: pathlib.Path) -> list[dict]:
    """Load sample data from JSON file."""
    try:
        with open(data_path, 'r') as file_handle:
            return json.load(file_handle)
    except FileNotFoundError:
        logger.error("Sample data does not exist, exiting...")
        sys.exit(1)


def write_csv(fieldnames: list[str], data: list[dict], filename: str) -> None:
    """Writes a CSV file containing the output of the Elasticsearch query result"""

    try:
        with open(filename, "w", newline="", encoding="utf-8") as file_handle:
            wr = csv.DictWriter(file_handle, fieldnames=fieldnames)
            wr.writeheader()
            wr.writerows(data)
            logger.info("Write to CSV successful.")
    except (IOError, OSError) as e:
            logger.error(f"Failed to write CSV: {e}")