"""Small, testable client for the World Bank Indicators API."""
from __future__ import annotations

import requests
import pandas as pd

BASE_URL = "https://api.worldbank.org/v2"
INDICATORS = {
    "GDP growth (annual %)": "NY.GDP.MKTP.KD.ZG",
    "Inflation, consumer prices (annual %)": "FP.CPI.TOTL.ZG",
    "Unemployment, total (% of labour force)": "SL.UEM.TOTL.ZS",
    "GDP per capita (current US$)": "NY.GDP.PCAP.CD",
}

def parse_observations(payload: list, start_year: int, end_year: int) -> pd.DataFrame:
    """Convert an API response into a tidy year/value table."""
    if not isinstance(payload, list) or len(payload) < 2 or not isinstance(payload[1], list):
        return pd.DataFrame(columns=["year", "value"])
    rows = []
    for item in payload[1]:
        try:
            year = int(item["date"])
        except (KeyError, TypeError, ValueError):
            continue
        if start_year <= year <= end_year:
            value = item.get("value")
            rows.append({"year": year, "value": float(value) if value is not None else None})
    return pd.DataFrame(rows, columns=["year", "value"]).sort_values("year").reset_index(drop=True)

def fetch_indicator(country: str, indicator: str, start_year: int, end_year: int, timeout: int = 20) -> pd.DataFrame:
    """Fetch one indicator for one ISO-3 country code and inclusive year range."""
    country = country.strip().lower()
    if len(country) != 3 or not country.isalpha():
        raise ValueError("country must be a three-letter ISO-3 code")
    if start_year > end_year:
        raise ValueError("start_year must be less than or equal to end_year")
    if not indicator or "/" in indicator:
        raise ValueError("indicator code is invalid")
    url = f"{BASE_URL}/country/{country}/indicator/{indicator}"
    response = requests.get(
        url,
        params={"date": f"{start_year}:{end_year}", "format": "json", "per_page": 20000},
        timeout=timeout,
    )
    response.raise_for_status()
    payload = response.json()
    if not isinstance(payload, list) or len(payload) < 2:
        raise ValueError("Unexpected response from the World Bank API")
    return parse_observations(payload, start_year, end_year)
