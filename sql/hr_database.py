import streamlit as st
st.markdown("""<style>.block-container {padding-top: 1rem !important; padding-bottom: 0rem !important;} header {visibility: hidden;}</style>""", unsafe_allow_html=True)
import pandas as pd
from sqlalchemy import create_engine

df = pd.read_csv("../data/HR_Employee_Cleaned.csv")

engine = create_engine("sqlite:///hr_database.db")

df.to_sql(
    "employees",
    engine,
    if_exists="replace",
    index=False
)

print("Database Created Successfully")




