import streamlit as st
import pandas as pd
from pathlib import Path

csv_path = Path(__file__).resolve().parent / "readings.csv"
data = pd.read_csv(csv_path)

st.title("Smart Room Dashboard")

latest = data.iloc[-1]

st.metric("Temperature", f"{latest['Temperature']} °C")
st.metric("Humidity", f"{latest['Humidity']} %")
st.write(f"Status: {latest['Status']}")

st.subheader("Temperature History")
st.line_chart(data["Temperature"])

st.subheader("Humidity History")
st.line_chart(data["Humidity"])

st.subheader("Sensor Readings")
st.dataframe(data)