import logging

from config import LOG_LEVEL, INDEX_NAME, SAMPLE_DATA_SCHEMA, SAMPLE_DATA_PATH, RESULTS_FILENAME
from elasticsearch_client import ElasticsearchClient
from processing import load_sample_data, write_csv

logging.basicConfig(level=LOG_LEVEL)
logger = logging.getLogger(__name__)

def extract_hits(query: dict) -> list[dict]:
    """Extract hits from Elasticsearch query response"""
    return query.get("hits", {}).get("hits", [])

def main():
    """Provides option menu with different queries."""

    with ElasticsearchClient() as es:
        es.create_index(INDEX_NAME, SAMPLE_DATA_SCHEMA)
        sample_data = load_sample_data(SAMPLE_DATA_PATH)
        for document in sample_data:
            es.index_document(INDEX_NAME, document)
        es.refresh_index(INDEX_NAME)

        print("""
    The following options are available:
    1) Print all timestamps of events originating from IP '10.0.5.23'
    2) Print all command lines of events with a score greater than 5
    3) Write severity, process name and description of all events between 09:20 and 09:30 to a CSV
    4) Print all machine names that contain "powershell.exe" in their command line
    5) Exit
        """
        )

        while True:
            try:
                choice = int(input("[?] Your option: "))
            except ValueError:
                logger.error("Invalid input. Please submit an integer.")
                continue
            match choice:
                case 1:
                    field = "ip_address"
                    query = "10.0.5.23"
                    query_result = extract_hits(es.term_query(INDEX_NAME, field, query))

                    if query_result:
                        for item in query_result:
                            print(item["_source"]["timestamp"])
                    continue
                case 2:
                    field = "score"
                    query = {"gt": 5}
                    query_result = extract_hits(es.range_query(INDEX_NAME, field, query))

                    if query_result:
                        for item in query_result:
                            print(item["_source"]["command_line"])
                    continue
                case 3:
                    field = "timestamp"
                    query = {
                        "gt": "2025-03-17T09:20:00Z",
                        "lt": "2025-03-17T09:30:00Z",
                    }
                    fieldnames = ["severity", "process_name", "description"]
                    query_result = extract_hits(es.range_query(INDEX_NAME, field, query))

                    if query_result:
                        output = []
                        for item in query_result:
                            output.append(
                                {
                                    field: item["_source"][field] for field in fieldnames
                                }
                            )
                        write_csv(fieldnames, output, RESULTS_FILENAME)
                    continue
                case 4:
                    field = "command_line"
                    query = "powershell.exe"
                    query_result = extract_hits(es.match_query(INDEX_NAME, field, query))
                    if query_result:
                        for item in query_result:
                            print(item["_source"]["machine"])
                    continue
                case 5:
                    return
                case _:
                    logger.warning("Unrecognized option.")
                    continue

if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        logger.info("Interrupted by user, exiting")