from datetime import date
import pandas as pd
import plotly.express as px
import streamlit as st

from econ_explorer.world_bank import INDICATORS, fetch_indicator

st.set_page_config(page_title="Economic Data Explorer", page_icon="📊", layout="wide")
st.title("📊 Economic Data Explorer")
st.caption("Explore economic indicators using the World Bank's public API.")

with st.sidebar:
    st.header("Explore")
    country = st.text_input("Country ISO-3 code", value="IND", max_chars=3).strip().upper()
    indicator_label = st.selectbox("Indicator", list(INDICATORS))
    current_year = date.today().year
    start_year, end_year = st.slider(
        "Year range", min_value=1960, max_value=current_year,
        value=(2000, min(2023, current_year))
    )
    load = st.button("Load data", type="primary", use_container_width=True)

indicator_code = INDICATORS[indicator_label]
st.info(f"**Selected:** {indicator_label} · **Country:** {country or '—'} · **Code:** `{indicator_code}`")

if load:
    if len(country) != 3 or not country.isalpha():
        st.error("Enter a three-letter ISO-3 country code, such as IND, USA, or BRA.")
        st.stop()
    try:
        with st.spinner("Requesting observations from the World Bank API..."):
            data = fetch_indicator(country, indicator_code, start_year, end_year)
        if data.empty:
            st.warning("No observations were returned for this selection.")
        else:
            st.session_state["economic_data"] = data
            st.session_state["selection"] = (country, indicator_label, start_year, end_year)
    except Exception as exc:
        st.error(f"Could not retrieve data: {exc}")

data = st.session_state.get("economic_data")
if data is not None and not data.empty:
    selection = st.session_state.get("selection")
    st.subheader(f"{selection[1]} — {selection[0]}")
    chart_data = data.dropna(subset=["value"]).sort_values("year")
    if chart_data.empty:
        st.warning("No numeric observations were available.")
    else:
        fig = px.line(chart_data, x="year", y="value", markers=True,
                      labels={"year": "Year", "value": selection[1]})
        fig.update_layout(hovermode="x unified")
        st.plotly_chart(fig, use_container_width=True)
    left, right = st.columns(2)
    left.metric("Observations", len(data))
    right.metric("Years with values", int(data["value"].notna().sum()))
    st.dataframe(data, use_container_width=True, hide_index=True)
    st.download_button(
        "Download CSV", data=data.to_csv(index=False).encode("utf-8"),
        file_name=f"{selection[0]}_{indicator_code}_{selection[2]}_{selection[3]}.csv",
        mime="text/csv"
    )
else:
    st.markdown("Choose an indicator and click **Load data**. The default country is `IND` (India). Data is fetched live; the app does not fabricate observations.")

st.divider()
st.caption("Source: World Bank Indicators API · https://api.worldbank.org/ · Verify original sources before citing.")
