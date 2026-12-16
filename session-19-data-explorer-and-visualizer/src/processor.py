# Save this as: src/processor.py

import csv
from typing import Optional


def flatten_country(country: dict) -> dict:
    """Extract and flatten relevant fields from a raw country record.

    Args:
        country: A single country dictionary from the API.

    Returns:
        A flat dictionary with standardized fields.
    """
    # TODO: Implement the function
    #   Use .get() with defaults for every field
    #   Handle nested structures: name.common, name.official
    #   Join languages dict values into a comma-separated string
    #   Join currencies dict values (each has a "name" key) into a string
    #   Get the first capital from the capitals list, or "N/A"
    name = country.get("name") or {}
    languages = country.get("languages") or {}
    currencies = country.get("currencies") or {}
    capitals = country.get("capital") or []

    return {
        "name": name.get("common", "Unknown"),
        "official_name": name.get("official", "Unknown"),
        "region": country.get("region") or "Unknown",
        "subregion": country.get("subregion") or "Unknown",
        "population": country.get("population", 0),
        "area": country.get("area", 0.0),
        "capital": capitals[0] if capitals else "N/A",
        "languages": ", ".join(languages.values()) if languages else "N/A",
        "currencies": ", ".join(c.get("name", "") for c in currencies.values()) if currencies else "N/A",
    }
    pass


def process_all(raw_data: list[dict]) -> list[dict]:
    """Process all raw country records into flat dictionaries.

    Args:
        raw_data: List of raw country dicts from the API.

    Returns:
        List of flattened country dictionaries.
    """
    # TODO: Implement the function
    #   Loop through raw_data
    #   Call flatten_country on each
    #   Use try/except to skip records that fail
    #   Print a warning for skipped records
    records = []
    for index, country in enumerate(raw_data):
        try:
            records.append(flatten_country(country))
        except Exception as error:
            print(f"Warning: skipped record {index}: {error}")
    return records
    pass


def save_processed_csv(records: list[dict], filepath: str) -> None:
    """Save processed records to a CSV file.

    Args:
        records: List of flat country dictionaries.
        filepath: Output CSV file path.
    """
    # TODO: Implement the function
    #   Handle empty records list
    #   Use csv.DictWriter with fieldnames from the first record
    #   Write header and all rows
    import os

    if not records:
        print("Warning: no records to save")
        return

    os.makedirs(os.path.dirname(filepath) or ".", exist_ok=True)
    with open(filepath, "w", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(file, fieldnames=list(records[0].keys()))
        writer.writeheader()
        writer.writerows(records)
    pass


# Add this function to: src/processor.py

import io
import csv


def records_to_csv_string(records: list[dict]) -> str:
    """Convert a list of dictionaries to a CSV-formatted string.

    Args:
        records: List of flat dictionaries.

    Returns:
        A string containing the CSV content.
    """
    # TODO: Implement the function
    #   1. Handle empty records list (return empty string)
    #   2. Create an io.StringIO buffer
    #   3. Use csv.DictWriter to write header + rows to the buffer
    #   4. Return buffer.getvalue()
    if not records:
        return ""
    buffer = io.StringIO()
    writer = csv.DictWriter(buffer, fieldnames=list(records[0].keys()))
    writer.writeheader()
    writer.writerows(records)
    return buffer.getvalue()
    pass
