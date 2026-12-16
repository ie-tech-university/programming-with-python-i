# Save this as: src/analyzer.py

import duckdb


def _query_as_dicts(sql: str) -> list[dict]:
    """Execute a SQL query and return results as a list of dicts."""
    con = duckdb.connect()
    result = con.execute(sql)
    columns = [desc[0] for desc in result.description]
    rows = result.fetchall()
    con.close()
    return [dict(zip(columns, row)) for row in rows]


def get_region_summary(csv_path: str = "data/processed/countries.csv") -> list[dict]:
    """Get summary statistics grouped by region.

    Returns:
        List of dicts with: region, country_count, total_population, avg_area
    """
    # TODO: Write the SQL query and call _query_as_dicts
    #   SELECT region, COUNT, SUM(population), ROUND(AVG(area), 1)
    #   GROUP BY region, ORDER BY total_population DESC
    sql = f"""
        SELECT region,
               COUNT(*) AS country_count,
               SUM(population) AS total_population,
               ROUND(AVG(area), 1) AS avg_area
        FROM read_csv_auto('{csv_path}')
        GROUP BY region
        ORDER BY total_population DESC
    """
    return _query_as_dicts(sql)
    pass


def get_top_countries(
    csv_path: str = "data/processed/countries.csv",
    n: int = 10,
    metric: str = "population"
) -> list[dict]:
    """Get the top N countries by a given metric.

    Args:
        csv_path: Path to the processed CSV.
        n: Number of results to return.
        metric: Column to sort by ("population" or "area").

    Returns:
        List of dicts with: name, region, and the metric value.
    """
    # TODO: Write a dynamic SQL query using the metric parameter
    #   Validate that metric is either "population" or "area"
    #   SELECT name, region, {metric} FROM ... ORDER BY {metric} DESC LIMIT {n}
    if metric not in ("population", "area"):
        raise ValueError(f"metric must be 'population' or 'area', not {metric!r}")
    sql = f"""
        SELECT name, region, {metric}
        FROM read_csv_auto('{csv_path}')
        ORDER BY {metric} DESC
        LIMIT {int(n)}
    """
    return _query_as_dicts(sql)
    pass


def search_countries(
    csv_path: str = "data/processed/countries.csv",
    query: str = ""
) -> list[dict]:
    """Search countries by name (case-insensitive).

    Args:
        csv_path: Path to the processed CSV.
        query: Search string.

    Returns:
        List of dicts with: name, region, population, capital.
    """
    # TODO: Use ILIKE for case-insensitive search
    #   WHERE name ILIKE '%{query}%'
    safe_query = query.replace("'", "''")
    sql = f"""
        SELECT name, region, population, capital
        FROM read_csv_auto('{csv_path}')
        WHERE name ILIKE '%{safe_query}%'
        ORDER BY name
    """
    return _query_as_dicts(sql)
    pass


def get_language_stats(
    csv_path: str = "data/processed/countries.csv"
) -> list[dict]:
    """Count how many countries list each language.

    Returns:
        Top 15 languages with: language, country_count.
    """
    # TODO: Use UNNEST(string_split(languages, ', ')) to explode languages
    #   Then GROUP BY and COUNT, ORDER BY count DESC, LIMIT 15
    sql = f"""
        SELECT language, COUNT(*) AS country_count
        FROM (
            SELECT UNNEST(string_split(languages, ', ')) AS language
            FROM read_csv_auto('{csv_path}')
        )
        WHERE language <> 'N/A'
        GROUP BY language
        ORDER BY country_count DESC, language
        LIMIT 15
    """
    return _query_as_dicts(sql)
    pass
