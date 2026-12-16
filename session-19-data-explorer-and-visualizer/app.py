# Save this as: app.py

import streamlit as st

# TODO: Import your modules
# from src.fetcher import fetch_with_cache
# from src.processor import process_all, save_processed_csv
# from src.analyzer import get_region_summary, get_top_countries, search_countries
import pandas as pd
from src.fetcher import fetch_with_cache
from src.processor import process_all, save_processed_csv, records_to_csv_string
from src.analyzer import get_region_summary, get_top_countries, search_countries, get_language_stats

# ── Constants ──
API_URL = "https://restcountries.com/v3.1/all"
RAW_PATH = "data/raw/countries.json"
CSV_PATH = "data/processed/countries.csv"


# TODO: Step 1 — Page configuration
# st.set_page_config(...)
st.set_page_config(page_title="Country Data Explorer", page_icon="🌍", layout="wide")
st.title("🌍 Country Data Explorer")


# TODO: Step 2 — Cached data loading function
# @st.cache_data(ttl=3600)
# def load_data(force_refresh=False):
#     raw = fetch_with_cache(API_URL, RAW_PATH, force_refresh)
#     records = process_all(raw)
#     save_processed_csv(records, CSV_PATH)
#     return records
@st.cache_data(ttl=3600)
def load_data(force_refresh=False):
    raw = fetch_with_cache(API_URL, RAW_PATH, force_refresh)
    records = process_all(raw)
    save_processed_csv(records, CSV_PATH)
    return records


# TODO: Step 3 — Sidebar filters
# with st.sidebar:
#     st.header("Filters")
#     ... selectbox, slider, text_input, button ...
with st.sidebar:
    st.header("Filters")
    region = st.selectbox("Region", ["All", "Africa", "Americas", "Antarctic", "Asia", "Europe", "Oceania"])
    min_population = st.slider("Minimum population", 0, 1_500_000_000, 0, step=1_000_000)
    search = st.text_input("Search country name")
    refresh = st.button("🔄 Refresh data from API")


# TODO: Step 4 — Load and filter data
# data = load_data()
# Apply region filter, population filter, search filter
if refresh:
    load_data.clear()
try:
    data = load_data(force_refresh=refresh)
except Exception as error:
    st.error(f"Could not load the country data: {error}. Check your internet connection and press Refresh.")
    st.stop()

filtered_data = data
if region != "All":
    filtered_data = [c for c in filtered_data if c["region"] == region]
filtered_data = [c for c in filtered_data if c["population"] >= min_population]
if search.strip():
    matching_names = {c["name"] for c in search_countries(CSV_PATH, search.strip())}
    filtered_data = [c for c in filtered_data if c["name"] in matching_names]

# Exercise 5: export the filtered data
csv_string = records_to_csv_string(filtered_data)
st.sidebar.write(f"Records to export: {len(filtered_data)}")
st.sidebar.download_button(
    label="📥 Download Filtered Data",
    data=csv_string,
    file_name="filtered_countries.csv",
    mime="text/csv"
)


# TODO: Step 5 — Metrics row
# col1, col2, col3 = st.columns(3)
# col1.metric(...)
total_population = sum(c["population"] for c in filtered_data)
average_area = sum(c["area"] for c in filtered_data) / len(filtered_data) if filtered_data else 0
col1, col2, col3 = st.columns(3)
col1.metric("Countries", f"{len(filtered_data)}")
col2.metric("Total population", f"{total_population:,}")
col3.metric("Average area (km²)", f"{average_area:,.0f}")


# TODO: Step 6 — Tabs with chart and table
# tab1, tab2 = st.tabs([...])
tab1, tab2 = st.tabs(["📊 Countries per region", "📋 Data"])
with tab1:
    if filtered_data:
        st.bar_chart(pd.DataFrame(filtered_data).groupby("region").size().rename("countries"))
    else:
        st.info("No countries match the filters. Try another region, a lower population or a different search.")
    st.caption("All countries per region (no filters):")
    st.dataframe(pd.DataFrame(get_region_summary(CSV_PATH)))
with tab2:
    st.dataframe(pd.DataFrame(filtered_data))


# TODO: Step 7 — Expander with top countries
# with st.expander("..."):
#     ...
with st.expander("🏆 Top 10 countries by population"):
    st.dataframe(pd.DataFrame(get_top_countries(CSV_PATH, 10, "population")))

# Exercise 6: language statistics
with st.expander("Language Statistics"):
    try:
        st.bar_chart(pd.DataFrame(get_language_stats(CSV_PATH)).set_index("language")["country_count"])
    except Exception as error:
        st.error(f"Could not calculate the language statistics: {error}")
