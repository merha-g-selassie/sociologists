from pathlib import Path
from time import sleep

from SPARQLWrapper import TURTLE

from .sparql import execute_query, load_query

WD_ENDPOINT = 'https://query-next.wikidata.org/sparql'

def fetch_sociologists(
        query_path: str | Path,
        limit: int = 500,
        offset: int = 0,
        ) -> dict:
    if limit < 1 or offset < 0:
        raise ValueError("Invalid pagination parameters")
    
    query = load_query(query_path)

    query = query.replace("__LIMIT__", str(limit))
    query = query.replace("__OFFSET__", str(offset))
    
    return execute_query(WD_ENDPOINT, query)

def batch_fetch_sociologists(
        query_path: str | Path,
        batch_size: int = 500,
        max_batches: int | None = None,
    ):
    offset = 0
    batch_number = 0

    while max_batches is None or batch_number < max_batches:
        results = fetch_sociologists(query_path, limit=batch_size, offset=offset)

        bindings = results["results"]["bindings"]

        if not bindings:
            break

        yield results

        persons = {
            row["person"]["value"]
            for row in bindings
        }

        if len(persons) < batch_size:
            break

        offset += batch_size
        batch_number += 1
        sleep(60)


def fetch_sociologists_rdf(
    query_path: str | Path,
    limit: int = 500,
    offset: int = 0,
) -> str:
    """Fetch sociologists as RDF."""

    if limit < 1 or offset < 0:
        raise ValueError("Invalid pagination parameters")

    query = load_query(query_path)
    query = query.replace("__LIMIT__", str(limit))
    query = query.replace("__OFFSET__", str(offset))

    result = execute_query(
        WD_ENDPOINT,
        query,
        response_format=TURTLE,
    )

    return result.decode("utf-8") if isinstance(result, bytes) else result