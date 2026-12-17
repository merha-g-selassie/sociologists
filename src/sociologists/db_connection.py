import os
from pathlib import Path
from urllib.request import Request, urlopen

from .sparql import execute_query


def get_endpoint() -> str:
    return os.getenv('GRAPHDB_ENDPOINT', 'http://localhost:7200/repositories/sociologists')

def check_connection() -> bool:
    results = execute_query(get_endpoint(), "ASK {}")
    
    return results['boolean']

def import_rdf(file_path: str | Path) -> None:
    request = Request(
        url=f"{get_endpoint()}/statements",
        data=Path(file_path).read_bytes(),
        headers={"Content-Type": "text/turtle"},
        method="POST",
    )

    with urlopen(request) as response:
        print("Import status:", response.status)
