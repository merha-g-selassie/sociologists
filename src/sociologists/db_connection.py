import os

from .sparql import execute_query


def get_endpoint() -> str:
    return os.getenv('GRAPHDB_ENDPOINT', 'http://localhost:7200/repositories/sociologists')

def check_connection() -> bool:
    results = execute_query(get_endpoint(), "ASK {}")
    
    return results['boolean']
