from elasticsearch import Elasticsearch

import config
import logging
import urllib3
import sys

logger = logging.getLogger(__name__)

class ElasticsearchClient:
    def __init__(self, elastic_url=config.ELASTIC_URL):
        # Only enable unverified certificate for localhost
        if not config.VERIFY_CERTIFICATE and elastic_url != "https://localhost:9200":
            raise ValueError("Unverified certificate only allowed for localhost, exiting.")
        if not config.VERIFY_CERTIFICATE:
            urllib3.disable_warnings(urllib3.exceptions.InsecureRequestWarning)

        self.es = Elasticsearch(
            elastic_url,
            basic_auth=(config.ELASTIC_USERNAME, config.ELASTIC_PASSWORD),
            verify_certs=config.VERIFY_CERTIFICATE, # Warning: Only for local development!
        )
    
    def __enter__(self):
        return self

    def __exit__(self, exc_type, exc_value, traceback):
        self.es.close()

    def create_index(self, index, schema=None):
        """Deletes index if exists and creates a new one)"""
        # Warning: This deletes the existing index. Only used for demonstration purposes.
        self.es.indices.delete(index=index, ignore_unavailable=True)
        return self.es.indices.create(index=index, body=schema)

    def refresh_index(self, index):
        """Refreshes index to make it instantly searchable"""
        return self.es.indices.refresh(index=index)

    def index_document(self, index, data):
        """Indexes a new document"""
        return self.es.index(index=index, document=data)

    def search_query(self, index: str, **qargs):
        """Executes a generic search query using passed arguments. Used by latter methods."""
        return self.es.search(index=index, **qargs)

    def range_query(self, index: str, field: str, range_arg: dict):
        """Executes range query"""
        return self.search_query(index, query={"range": {field: range_arg}})

    def term_query(self, index: str, field, query: str):
        """Executes term query"""
        return self.search_query(index, query={"term": {field: query}})

    def match_query(self, index: str, field: str, query: str):
        """Executes match query"""
        return self.search_query(index, query={"match": {field: query}})
