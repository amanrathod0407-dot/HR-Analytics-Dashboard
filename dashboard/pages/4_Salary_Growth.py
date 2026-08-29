import streamlit as st
import pandas as pd
import plotly.express as px
import numpy as np

st.set_page_config(page_title="Salary Growth & Pay Equity", layout="wide", initial_sidebar_state="expanded")

# Custom CSS for Sleek Enterprise Styling & Uniform Design
st.markdown("""
<style>
    .stApp {
        background-color: #f8fafc;
    }
    .block-container { padding-top: 1.5rem !important; }
    
    /* Clean Metric Card Design */
    div.stMetric {
        background-color: #ffffff;
        padding: 18px 20px;
        border-radius: 12px;
        box-shadow: 0 4px 15px rgba(0, 0, 0, 0.03);
        border: 1px solid #e2e8f0;
        transition: transform 0.2s ease;
    }
    div.stMetric:hover {
        transform: translateY(-2px);
        box-shadow: 0 6px 20px rgba(0, 0, 0, 0.06);
    }
    
    h1, h2, h3 {
        color: #0f172a;
        font-family: 'Inter', sans-serif;
    }
</style>
""", unsafe_allow_html=True)

st.title("📈 Compensation Modeling & Pay Equity Diagnostics")
st.markdown("*Comprehensive Analysis of Payroll Distribution, Gender Pay Parity, and Salary Trajectories*")
st.markdown("---")

@st.cache_data
def get_compensation_data():
    np.random.seed(42)
    n = 600
    depts = ['Engineering', 'Sales', 'Research & Development', 'Human Resources', 'Marketing', 'Finance']
    levels = ['Associate', 'Mid-Level', 'Senior', 'Lead / Manager', 'Director']
    
    return pd.DataFrame({
        'Department': np.random.choice(depts, n),
        'Job_Level': np.random.choice(levels, n, p=[0.35, 0.30, 0.20, 0.10, 0.05]),
        'Years_At_Company': np.random.randint(1, 18, n),
        'Salary': np.random.randint(48000, 185000, n),
        'Gender': np.random.choice(['Male', 'Female'], n, p=[0.52, 0.48]),
        'Compa_Ratio': np.random.uniform(0.75, 1.30, n)
    })

df = get_compensation_data()

# KPI Row with Clean Card Layout
s1, s2, s3, s4 = st.columns(4)
with s1:
    st.metric("Total Annual Payroll", f"${df['Salary'].sum()/1e6:.2f}M")
with s2:
    male_avg = df[df['Gender']=='Male']['Salary'].mean()
    female_avg = df[df['Gender']=='Female']['Salary'].mean()
    pay_gap = ((male_avg - female_avg) / male_avg) * 100
    st.metric("Gender Pay Gap", f"{pay_gap:.1f}%", help="Positive value indicates Male avg salary exceeds Female avg salary")
with s3:
    st.metric("Underpaid Staff (< 85% Compa)", f"{(df['Compa_Ratio'] < 0.85).sum()} Staff")
with s4:
    st.metric("Top Salary Tier (> $150k)", f"{(df['Salary'] > 150000).sum()} Staff")

st.markdown("<br>", unsafe_allow_html=True)

col1, col2 = st.columns(2)
with col1:
    st.subheader("📈 Salary Growth Curve vs Experience (OLS)")
    fig_ols = px.scatter(df, x="Years_At_Company", y="Salary", color="Department",
                         trendline="ols", template="plotly_white", opacity=0.7)
    fig_ols.update_layout(margin=dict(t=10, l=10, r=10, b=10))
    st.plotly_chart(fig_ols, use_container_width=True)

with col2:
    st.subheader("🍩 Payroll Spend Allocation by Department")
    dept_pay = df.groupby('Department')['Salary'].sum().reset_index()
    fig_donut = px.pie(dept_pay, names='Department', values='Salary', hole=0.4, template="plotly_white")
    fig_donut.update_layout(margin=dict(t=10, l=10, r=10, b=10))
    st.plotly_chart(fig_donut, use_container_width=True)

st.markdown("---")

col3, col4 = st.columns(2)
with col3:
    st.subheader("⚖️ Pay Equity by Gender across Job Levels")
    fig_eq = px.box(df, x="Job_Level", y="Salary", color="Gender", template="plotly_white",
                    color_discrete_map={'Male': '#1f77b4', 'Female': '#ef553b'})
    fig_eq.update_layout(margin=dict(t=10, l=10, r=10, b=10))
    st.plotly_chart(fig_eq, use_container_width=True)

with col4:
    st.subheader("📊 Compa-Ratio Band Spread by Department")
    fig_compa = px.histogram(df, x="Compa_Ratio", color="Department", nbins=20, barmode="overlay", template="plotly_white")
    fig_compa.add_vline(x=1.0, line_dash="dash", line_color="red", annotation_text="Market Parity (100%)")
    fig_compa.update_layout(margin=dict(t=10, l=10, r=10, b=10))
    st.plotly_chart(fig_compa, use_container_width=True)