import streamlit as st
import pandas as pd
import plotly.express as px
import numpy as np

st.set_page_config(page_title="HR Analytics Dashboard", layout="wide", initial_sidebar_state="expanded")

# Custom CSS for Professional Enterprise UI & Consistent Theme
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

@st.cache_data
def load_data():
    np.random.seed(42)
    n = 1000
    depts = ['Engineering', 'Sales', 'HR', 'Marketing', 'Finance']
    return pd.DataFrame({
        'Emp_ID': [f'EMP-{i:04d}' for i in range(1, n + 1)],
        'Department': np.random.choice(depts, n),
        'Salary': np.random.randint(40000, 150000, n),
        'Attrition': np.random.choice(['Yes', 'No'], n, p=[0.15, 0.85]),
        'Years_At_Company': np.random.randint(1, 15, n),
        'Job_Satisfaction': np.random.randint(1, 6, n),
        'Age': np.random.randint(22, 60, n)
    })

df = load_data()

st.title("Professional HR Analytics Hub")
st.markdown("*Enterprise Workforce Intelligence & Real-time Operations*")
st.markdown("---")

# KPI Metrics with Styled Layout Cards
c1, c2, c3, c4 = st.columns(4)
with c1:
    st.metric("Total Employees", f"{len(df):,}")
with c2:
    att_rate = (df['Attrition'] == 'Yes').mean() * 100
    st.metric("Attrition Rate", f"{att_rate:.1f}%", delta="-0.8% MoM", delta_color="inverse")
with c3:
    avg_sal = df['Salary'].mean()
    st.metric("Avg Salary", f"${avg_sal:,.0f}")
with c4:
    avg_tenure = df['Years_At_Company'].mean()
    st.metric("Avg Tenure", f"{avg_tenure:.1f} Yrs")

st.markdown("<br>", unsafe_allow_html=True)

col1, col2 = st.columns(2)
with col1:
    st.subheader("Department Wise Attrition")
    dept_attr = df.groupby(['Department', 'Attrition']).size().reset_index(name='Count')
    fig1 = px.bar(dept_attr, x='Department', y='Count', color='Attrition', barmode='group',
                  template='plotly_white', color_discrete_map={'Yes': '#ef553b', 'No': '#1f77b4'})
    fig1.update_layout(margin=dict(t=10, l=10, r=10, b=10))
    st.plotly_chart(fig1, use_container_width=True)

with col2:
    st.subheader("Salary Distribution by Dept")
    fig2 = px.box(df, x='Department', y='Salary', color='Department', template='plotly_white')
    fig2.update_layout(margin=dict(t=10, l=10, r=10, b=10), showlegend=False)
    st.plotly_chart(fig2, use_container_width=True)

st.markdown("---")
st.subheader("Workforce Directory Preview")
st.dataframe(df.head(50), use_container_width=True, height=350)