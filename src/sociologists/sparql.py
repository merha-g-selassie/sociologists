from pathlib import Path

from SPARQLWrapper import JSON, POST, SPARQLWrapper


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
    # POST : la requête part dans le corps de la demande, pas dans l'URL (pas de limite de longueur)
    client.setMethod(POST)

    return client.query().convert()