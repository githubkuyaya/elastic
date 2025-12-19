import logging
import os
import pathlib

from dotenv import load_dotenv

# read .env file
load_dotenv()

ELASTIC_USERNAME = os.environ.get("ELASTIC_USERNAME", "elastic")
ELASTIC_PASSWORD = os.environ.get("ELASTIC_PASSWORD")
if not ELASTIC_PASSWORD:
    raise ValueError("ELASTIC_PASSWORD must be set")
ELASTIC_URL = os.environ.get("ELASTIC_URL", "https://localhost:9200")
VERIFY_CERTIFICATE = True
LOG_LEVEL = logging.INFO

RESULTS_FILENAME = "results.csv"

INDEX_NAME = "events"

SAMPLE_DATA_PATH = pathlib.Path("data/sample.json")

SAMPLE_DATA_SCHEMA = {
    "mappings": {
        "properties": {
            "timestamp": {"type": "date"},
            "machine": {"type": "keyword"},
            "ip_address": {"type": "ip"},
            "severity": {"type": "keyword"},
            "score": {"type": "integer"},
            "process_name": {"type": "keyword"},
            "command_line": {"type": "text"},
            "description": {"type": "text"}
        }
    }
}
