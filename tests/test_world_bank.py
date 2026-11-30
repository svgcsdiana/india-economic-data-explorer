import pytest
from econ_explorer.world_bank import parse_observations, fetch_indicator

def test_parse_observations_filters_and_sorts_years():
    payload = [{"page": 1}, [
        {"date": "2021", "value": 2.5},
        {"date": "2019", "value": None},
        {"date": "2010", "value": 1.2},
        {"date": "not-a-year", "value": 8},
    ]]
    result = parse_observations(payload, 2015, 2022)
    assert result["year"].tolist() == [2019, 2021]
    assert pd_isna(result["value"].iloc[0])
    assert result["value"].iloc[1] == 2.5

def pd_isna(value):
    return value != value

def test_parse_empty_payload():
    result = parse_observations([], 2000, 2020)
    assert list(result.columns) == ["year", "value"]
    assert result.empty

@pytest.mark.parametrize("country", ["IN", "INDIA", "1ND", ""])
def test_rejects_invalid_country(country):
    with pytest.raises(ValueError):
        fetch_indicator(country, "NY.GDP.MKTP.KD.ZG", 2000, 2020)

def test_rejects_reversed_year_range():
    with pytest.raises(ValueError):
        fetch_indicator("IND", "NY.GDP.MKTP.KD.ZG", 2022, 2000)
