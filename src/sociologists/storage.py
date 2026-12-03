# Save batches in JSON files
import json
from pathlib import Path
from time import sleep
from urllib.request import Request, urlopen

from .db_connection import get_endpoint
from .wikidata import fetch_sociologists, fetch_sociologists_rdf


def save_json(data: dict, path: str | Path) -> None:
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)

    temp_path = path.with_suffix(".json.tmp")
    temp_path.write_text(
        json.dumps(data, ensure_ascii=False, indent=2),
        encoding="utf-8",
    )
    temp_path.replace(path)


def load_json(path: str | Path) -> dict:
    return json.loads(Path(path).read_text(encoding="utf-8"))

def save_sociologists(
    query_path: str | Path,
    output_dir: str | Path,
    batch_size: int = 500,
    max_batches: int = 2,
    delay: int = 60,        
) -> None:
    output_dir = Path(output_dir)
    output_dir.mkdir(parents=True, exist_ok=True)

    fetched = 0

    for i in range(max_batches):
        offset = i * batch_size
        file_path = output_dir / f"sociologists_{offset:06d}.json"

        if file_path.exists():
            results = load_json(file_path)
            print(f"Already saved :  {file_path.name}")
        else:
            if fetched > 0:
                sleep(delay)

            results = fetch_sociologists(query_path, limit=batch_size, offset=offset)

            if not results["results"]["bindings"]:
                break

            save_json(results, file_path)
            fetched += 1

            print(f"Saved : {file_path.name}")

        persons = {
            row["person"]["value"]
            for row in results["results"]["bindings"]
        }

        if (len(persons) < batch_size):
            break

def load_sociologists(input_dir: str | Path) -> list[dict]:
    files = sorted(Path(input_dir).glob("sociologists_*.json"))

    return [load_json(file) for file in files]

def save_rdf(rdf: str, path: str | Path) -> None:
    """Save RDF data to a Turtle file."""
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)

    temp_path = path.with_suffix(".ttl.tmp")
    temp_path.write_text(rdf, encoding="utf-8")
    temp_path.replace(path)

def save_sociologists_rdf_batches(
    query_path: str | Path,
    output_dir: str | Path,
    batch_size: int = 500,
    max_batches: int = 2,
    delay: int = 10,
) -> None:
    output_dir = Path(output_dir)
    output_dir.mkdir(parents=True, exist_ok=True)

    fetched = False

    for i in range(max_batches):
        offset = i * batch_size
        file_path = output_dir / f"sociologists_{offset:06d}.ttl"

        if file_path.exists():
            print(f"Already saved: {file_path.name}")
            continue

        if fetched:
            sleep(delay)

        rdf = fetch_sociologists_rdf(
            query_path,
            limit=batch_size,
            offset=offset,
        )

        if not rdf.strip():
            break

        save_rdf(rdf, file_path)
        fetched = True

        print(f"Saved: {file_path.name}")


def import_rdf(file_path: str | Path) -> None:
    path = Path(file_path)

    request = Request(
        url=f"{get_endpoint().rstrip('/')}/statements",
        data=path.read_bytes(),
        headers={'Content-Type': 'text/turtle'},
        method='POST'
    )

    with urlopen(request, timeout=120) as response:
        print(f'Import status: {response.status}')


def import_rdf_directory(directory: str | Path) -> None:
    files = sorted(Path(directory).glob('*.ttl'))

    if not files:
        raise FileNotFoundError("No Turtle files found")

    for file in files:
        print(f'Importing: {file.name}')
        import_rdf(file)