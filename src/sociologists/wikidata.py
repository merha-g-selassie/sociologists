from pathlib import Path

from .sparql import execute_query, load_query

WD_ENDPOINT = 'https://query.wikidata.org/sparql'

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