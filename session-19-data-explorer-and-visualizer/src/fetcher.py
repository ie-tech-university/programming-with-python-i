# Save this as: src/fetcher.py

import requests
import json
import os
from typing import Optional

BASE_URL = "https://restcountries.com/v3.1/all"


def fetch_countries(url: str = BASE_URL) -> list[dict]:
    """Fetch country data from the REST Countries API.

    Args:
        url: The API endpoint URL.

    Returns:
        List of country dictionaries.
    """
    # TODO: Implement the function
    #   1. Send a GET request with timeout=10
    #   2. Call raise_for_status()
    #   3. Return the parsed JSON
    #   4. Handle Timeout, HTTPError, and JSONDecodeError separately
    # The /all endpoint only answers when you name the fields you need (max 10)
    fields = "name,region,subregion,population,area,capital,languages,currencies"
    try:
        response = requests.get(url, params={"fields": fields}, timeout=10)
        response.raise_for_status()
        return response.json()
    except requests.exceptions.Timeout:
        print(f"Error: the request to {url} took longer than 10 seconds")
        raise
    except requests.exceptions.HTTPError as error:
        print(f"Error: the API returned an HTTP error: {error}")
        raise
    except json.JSONDecodeError:
        print("Error: the API response is not valid JSON")
        raise
    pass


def fetch_with_cache(
    url: str = BASE_URL,
    cache_path: str = "data/raw/countries.json",
    force_refresh: bool = False
) -> list[dict]:
    """Fetch data from API or load from local cache.

    Args:
        url: The API endpoint.
        cache_path: Path to the local cache file.
        force_refresh: If True, ignore cache and re-fetch.

    Returns:
        List of country dictionaries.
    """
    # TODO: Implement the function
    #   1. If cache_path exists AND force_refresh is False, load and return from file
    #   2. Otherwise, call fetch_countries(url)
    #   3. Create parent directories with os.makedirs(..., exist_ok=True)
    #   4. Save the data to cache_path as JSON
    #   5. Return the data
    if os.path.exists(cache_path) and not force_refresh:
        with open(cache_path, "r", encoding="utf-8") as file:
            return json.load(file)

    data = fetch_countries(url)
    os.makedirs(os.path.dirname(cache_path) or ".", exist_ok=True)
    with open(cache_path, "w", encoding="utf-8") as file:
        json.dump(data, file, ensure_ascii=False, indent=2)
    return data
    pass
