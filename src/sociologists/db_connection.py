import os
from pathlib import Path
from urllib.parse import quote
from urllib.request import Request, urlopen

from .sparql import execute_query


def get_endpoint() -> str:
    return os.getenv('GRAPHDB_ENDPOINT', 'http://localhost:7200/repositories/sociologists')

def check_connection() -> bool:
    results = execute_query(get_endpoint(), "ASK {}")
    
    return results['boolean']

def import_rdf(file_path: str | Path, graph: str) -> None:
    context = quote(f"<{graph}>")

    request = Request(
        url=f"{get_endpoint()}/statements?context={context}",
        data=Path(file_path).read_bytes(),
        headers={"Content-Type": "text/turtle"},
        method="PUT",
    )

    with urlopen(request) as response:
        print("Import status:", response.status)
