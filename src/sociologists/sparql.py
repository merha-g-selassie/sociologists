from pathlib import Path

from SPARQLWrapper import JSON, SPARQLWrapper


def load_query(file_path: str | Path) -> str:
    return Path(file_path).read_text(encoding="utf-8")

def execute_query(
        endpoint_url: str,
        query: str,
        response_format: str = JSON
):
    client = SPARQLWrapper(
        endpoint_url,
    )

    client.setQuery(query)
    client.setReturnFormat(response_format)

    return client.query().convert()