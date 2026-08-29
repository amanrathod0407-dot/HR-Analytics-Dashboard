import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
import numpy as np

st.set_page_config(page_title="Attrition Analysis", layout="wide", initial_sidebar_state="expanded")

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

st.title("⚠️ Diagnostic Attrition Risk & Retention Analytics")
st.markdown("*Deep Dive into Turnover Drivers, Burnout Metrics, and Retention Warning Signals*")
st.markdown("---")

@st.cache_data
def get_attrition_risk_data():
    np.random.seed(42)
    n = 600
    return pd.DataFrame({
        'Department': np.random.choice(['Engineering', 'Sales', 'Research & Development', 'Human Resources', 'Marketing', 'Finance'], n),
        'Attrition': np.random.choice(['Yes', 'No'], n, p=[0.14, 0.86]),
        'OverTime': np.random.choice(['Yes', 'No'], n, p=[0.32, 0.68]),
        'DistanceFromHome_KM': np.random.randint(1, 40, n),
        'Job_Satisfaction': np.random.choice([1, 2, 3, 4], n, p=[0.15, 0.25, 0.40, 0.20]),
        'WorkLifeBalance': np.random.choice([1, 2, 3, 4], n, p=[0.10, 0.30, 0.45, 0.15]),
        'MonthlyIncome': np.random.randint(3000, 16000, n),
        'YearsSinceLastPromotion': np.random.randint(0, 8, n)
    })

df = get_attrition_risk_data()

# Top KPIs with Styled Columns
a1, a2, a3, a4 = st.columns(4)
ot_att = (df[df['OverTime']=='Yes']['Attrition']=='Yes').mean() * 100
no_ot_att = (df[df['OverTime']=='No']['Attrition']=='Yes').mean() * 100

with a1:
    st.metric("Overtime Multiplier", f"{ot_att/max(no_ot_att, 1):.1f}x", help="Ratio of attrition in overtime workers vs non-overtime workers")
with a2:
    st.metric("Avg Distance (Exited)", f"{df[df['Attrition']=='Yes']['DistanceFromHome_KM'].mean():.1f} KM")
with a3:
    st.metric("Promotion Stagnation", f"{df[df['Attrition']=='Yes']['YearsSinceLastPromotion'].mean():.1f} Yrs")
with a4:
    high_risk_cnt = len(df[(df['OverTime']=='Yes') & (df['Job_Satisfaction']<=2) & (df['DistanceFromHome_KM']>20)])
    st.metric("High-Risk Talent Pool", f"{high_risk_cnt} Staff", delta_color="inverse")

st.markdown("<br>", unsafe_allow_html=True)

col1, col2 = st.columns(2)
with col1:
    st.subheader("🔥 Satisfaction vs OverTime Attrition Heatmap")
    heat_data = df.pivot_table(index='Job_Satisfaction', columns='OverTime', values='Attrition',
                               aggfunc=lambda x: (x == 'Yes').mean() * 100)
    fig_heat = px.imshow(heat_data, text_auto=".1f", color_continuous_scale="Reds",
                         labels=dict(x="Overtime", y="Satisfaction Rating (1=Low, 4=High)", color="Attrition %"),
                         template="plotly_white")
    fig_heat.update_layout(margin=dict(t=10, l=10, r=10, b=10))
    st.plotly_chart(fig_heat, use_container_width=True)

with col2:
    st.subheader("🏡 Commute Distance vs Attrition Spread")
    fig_box = px.box(df, x="Attrition", y="DistanceFromHome_KM", color="Attrition",
                     points="all", template="plotly_white", color_discrete_map={'Yes': '#ef553b', 'No': '#00cc96'})
    fig_box.update_layout(margin=dict(t=10, l=10, r=10, b=10))
    st.plotly_chart(fig_box, use_container_width=True)

st.markdown("---")

col3, col4 = st.columns(2)
with col3:
    st.subheader("⏳ Promotion Stagnation vs Attrition")
    fig_prom = px.histogram(df, x="YearsSinceLastPromotion", color="Attrition", barmode="group",
                            template="plotly_white", color_discrete_map={'Yes': '#ef553b', 'No': '#1f77b4'})
    fig_prom.update_layout(margin=dict(t=10, l=10, r=10, b=10))
    st.plotly_chart(fig_prom, use_container_width=True)

with col4:
    st.subheader("💵 Income Density vs Retention Contour")
    fig_dens = px.density_contour(df, x="MonthlyIncome", y="DistanceFromHome_KM", color="Attrition", template="plotly_white")
    fig_dens.update_layout(margin=dict(t=10, l=10, r=10, b=10))
    st.plotly_chart(fig_dens, use_container_width=True)