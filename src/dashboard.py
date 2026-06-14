import streamlit as st
import sqlite3
import pandas as pd

st.set_page_config(
    page_title="Smart Agriculture",
    layout="wide"
)

st.title(
    "IoT Smart Agriculture Dashboard"
)

conn = sqlite3.connect(
    "data/farm.db"
)

df = pd.read_sql(
    "SELECT * FROM sensor_data",
    conn
)

conn.close()

if df.empty:

    st.warning(
        "No data available"
    )

else:

    col1, col2, col3 = st.columns(3)

    col1.metric(
        "Avg Temp",
        round(df["temperature"].mean(),2)
    )

    col2.metric(
        "Avg Humidity",
        round(df["humidity"].mean(),2)
    )

    col3.metric(
        "Avg Soil",
        round(df["soil_moisture"].mean(),2)
    )

    st.subheader(
        "Temperature Trend"
    )

    st.line_chart(
        df["temperature"]
    )

    st.subheader(
        "Soil Moisture Trend"
    )

    st.line_chart(
        df["soil_moisture"]
    )

    st.subheader(
        "Latest Records"
    )

    st.dataframe(
        df.tail(20)
    )