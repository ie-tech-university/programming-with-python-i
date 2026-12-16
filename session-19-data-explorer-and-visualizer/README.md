# Country Data Explorer

Capstone lab for Python I (Session 19). A Streamlit dashboard that fetches live country data from the [REST Countries API](https://restcountries.com), caches it locally, cleans it into a CSV file, analyzes it with DuckDB SQL and shows the results in an interactive dashboard.

## Features

- **Fetch and cache:** downloads all countries once and stores them in `data/raw/countries.json`; the "Refresh data from API" button fetches them again.
- **Clean:** flattens the nested API records into one row per country (`data/processed/countries.csv`).
- **Analyze with DuckDB:** region summary, top countries by population or area, case-insensitive name search and language statistics.
- **Dashboard:** filters for region, minimum population and name; metrics; a chart of countries per region; a data table; the top 10 countries by population; language statistics.
- **Export:** download the currently filtered countries as `filtered_countries.csv`.
- **Error handling:** if the API cannot be reached, the dashboard shows an error message instead of crashing.

## Project structure

```
.
├── app.py              # Streamlit dashboard
├── src/
│   ├── fetcher.py      # API requests and local cache
│   ├── processor.py    # Flattening records and writing CSV
│   └── analyzer.py     # DuckDB SQL queries
├── data/
│   ├── raw/            # Cached API response (not in git)
│   └── processed/      # Clean CSV used by DuckDB
├── pyproject.toml
└── README.md
```

## Install

You need [uv](https://docs.astral.sh/uv/). In this folder, run:

```bash
uv sync
```

## Run

```bash
uv run streamlit run app.py
```

The dashboard opens in your browser at http://localhost:8501. The first start downloads the data from the API; after that it loads from the local cache.

## Data source

Country data comes from the free REST Countries API (`https://restcountries.com/v3.1/all`). That endpoint only answers when the request lists the fields it needs, so `src/fetcher.py` asks for: name, region, subregion, population, area, capital, languages and currencies.
