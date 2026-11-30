# India Economic Data Explorer

An open-source Streamlit application for exploring economic indicators using the World Bank Indicators API.

**Status:** early-stage educational project. Not investment, policy, or official statistical advice.

## Features
- Explore GDP growth, inflation, unemployment, and GDP per capita.
- Select a country and year range.
- Fetch observations from the World Bank API.
- Download selected observations as CSV.
- Clear source attribution and basic data validation.

## Quick start
```bash
python -m venv .venv
# Windows: .venv\\Scripts\\activate
# macOS/Linux: source .venv/bin/activate
pip install -r requirements.txt
streamlit run app.py
```

## Data source
Data is retrieved at runtime from https://api.worldbank.org/. Coverage and update frequency vary by indicator and country.

## Contributing
See [CONTRIBUTING.md](CONTRIBUTING.md). Tests: `pytest`.

## License
MIT. See [LICENSE](LICENSE).
