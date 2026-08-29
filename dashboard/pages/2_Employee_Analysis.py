import streamlit as st
import pandas as pd
import plotly.express as px
import numpy as np

st.set_page_config(page_title="Employee Analysis", layout="wide", initial_sidebar_state="expanded")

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

st.title("👤 Advanced Demographics, Performance & Diversity Matrix")
st.markdown("*Detailed Insights into Workforce Diversity, Performance Ratings, and Experience Spread*")
st.markdown("---")

@st.cache_data
def get_demographics_data():
    np.random.seed(42)
    n = 600
    depts = ['Engineering', 'Sales', 'Research & Development', 'Human Resources', 'Marketing', 'Finance']
    genders = ['Male', 'Female', 'Non-Binary']
    edu = ['Bachelor', 'Master', 'Doctorate', 'Associate']
    perf = ['Needs Improvement', 'Meets Expectations', 'Exceeds Expectations', 'Outstanding']
    
    return pd.DataFrame({
        'Department': np.random.choice(depts, n),
        'Age': np.random.randint(21, 62, n),
        'Gender': np.random.choice(genders, n, p=[0.51, 0.46, 0.03]),
        'Education_Level': np.random.choice(edu, n, p=[0.45, 0.35, 0.10, 0.10]),
        'Performance_Rating': np.random.choice(perf, n, p=[0.08, 0.52, 0.25, 0.15]),
        'Salary': np.random.randint(50000, 180000, n),
        'Training_Hours_YTD': np.random.randint(8, 90, n),
        'Years_At_Company': np.random.randint(1, 16, n)
    })

df = get_demographics_data()

# KPI Row with Clean Card Layout
m1, m2, m3, m4 = st.columns(4)
with m1:
    st.metric("Female Representation", f"{(df['Gender']=='Female').mean()*100:.1f}%")
with m2:
    high_perf = (df['Performance_Rating'].isin(['Exceeds Expectations', 'Outstanding'])).mean() * 100
    st.metric("High Performers", f"{high_perf:.1f}%")
with m3:
    st.metric("Avg Training Hours YTD", f"{df['Training_Hours_YTD'].mean():.1f} Hrs")
with m4:
    adv_degree = (df['Education_Level'].isin(['Master', 'Doctorate'])).mean() * 100
    st.metric("Advanced Degree Ratio", f"{adv_degree:.1f}%")

st.markdown("<br>", unsafe_allow_html=True)

# Row 1: Sunburst Diversity Drill-Down & Bubble Scatter
col1, col2 = st.columns(2)
with col1:
    st.subheader("🌐 Diversity Hierarchy (Dept -> Education -> Gender)")
    fig_sun = px.sunburst(df, path=['Department', 'Education_Level', 'Gender'], color='Salary',
                          color_continuous_scale='Viridis', template='plotly_white')
    fig_sun.update_layout(margin=dict(t=10, l=10, r=10, b=10))
    st.plotly_chart(fig_sun, use_container_width=True)

with col2:
    st.subheader("🎯 Experience vs Salary (Bubble = Training Hours)")
    fig_bub = px.scatter(df, x="Age", y="Salary", color="Department",
                         size="Training_Hours_YTD", hover_data=['Performance_Rating'],
                         template='plotly_white', opacity=0.8)
    fig_bub.update_layout(margin=dict(t=10, l=10, r=10, b=10))
    st.plotly_chart(fig_bub, use_container_width=True)

st.markdown("---")

# Row 2: Performance Matrix & Age Violin Plot
col3, col4 = st.columns(2)
with col3:
    st.subheader("⭐ Department vs Performance Score Breakdown")
    perf_cross = pd.crosstab(df['Department'], df['Performance_Rating'], normalize='index') * 100
    fig_perf = px.bar(perf_cross, x=perf_cross.index, y=perf_cross.columns, barmode='stack', template='plotly_white')
    fig_perf.update_layout(yaxis_title="Percentage (%)", margin=dict(t=10, l=10, r=10, b=10))
    st.plotly_chart(fig_perf, use_container_width=True)

with col4:
    st.subheader("🎻 Age Spread across Gender Tiers")
    fig_viol = px.violin(df, x="Gender", y="Age", color="Gender", box=True, points="all", template="plotly_white")
    fig_viol.update_layout(margin=dict(t=10, l=10, r=10, b=10))
    st.plotly_chart(fig_viol, use_container_width=True)