import pandas as pd


def to_dataframe(results: dict) -> pd.DataFrame:
    """Convert SPARQL JSON results to a DataFrame."""
    rows = [
        {key: value["value"] for key, value in row.items()}
        for row in results["results"]["bindings"]
    ]

    return pd.DataFrame(rows)


def unique_values(series: pd.Series) -> list:
    """Return unique, non-null values as a sorted list."""
    return sorted(series.dropna().unique().tolist())


def group_people(df: pd.DataFrame) -> pd.DataFrame:
    """Group multiple birth dates and places by person."""
    return df.groupby(
        ["person", "personLabel"],
        as_index=False,
    ).agg(
        birthDates=("birthDate", unique_values),
        birthPlaces=("birthPlace", unique_values),
    )