import streamlit as st
import pandas as pd

st.title("Air Quality Monitoring Dashboard")

df = pd.read_csv("data/air_quality_log.csv")

st.subheader("Air Quality Data")
st.dataframe(df)

st.subheader("AQI Trend Graph")
st.line_chart(df["AQI"])

st.subheader("Temperature Trend Graph")
st.line_chart(df["Temperature"])

st.subheader("Humidity Trend Graph")
st.line_chart(df["Humidity"])