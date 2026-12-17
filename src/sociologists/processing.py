import pandas as pd


def to_dataframe(results: dict) -> pd.DataFrame:
    """Convert SPARQL JSON results to a DataFrame."""
    rows = [
        {key: value["value"] for key, value in row.items()}
        for row in results["results"]["bindings"]
    ]

    return pd.DataFrame(rows)