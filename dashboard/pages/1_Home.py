import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
import numpy as np

# Safe page configuration for multi-page architectures
try:
    st.set_page_config(
        page_title="Executive HR Command Center",
        layout="wide",
        initial_sidebar_state="expanded"
    )
except st.errors.StreamlitAPIException:
    pass

# Custom CSS for Sleek Sidebar & Professional Enterprise UI
st.markdown("""
<style>
    .stApp {
        background-color: #f8fafc;
    }
    .block-container { padding-top: 1.5rem !important; }
    
    /* Sleek Sidebar Styling */
    section[data-testid="stSidebar"] {
        background-color: #ffffff;
        border-right: 1px solid #e2e8f0;
    }
    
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

st.title("📊 Executive Workforce & HR Command Center")
st.markdown("*Real-time Operations, Workforce Distribution, and Strategic Metrics*")
st.markdown("---")

@st.cache_data
def load_executive_dataset():
    np.random.seed(42)
    n = 600
    depts = ['Engineering', 'Sales', 'Research & Development', 'Human Resources', 'Marketing', 'Finance']
    roles = {
        'Engineering': ['Software Engineer', 'Tech Lead', 'DevOps', 'Data Scientist'],
        'Sales': ['Sales Rep', 'Account Executive', 'Sales Manager'],
        'Research & Development': ['Research Scientist', 'Lab Tech', 'R&D Director'],
        'Human Resources': ['HR Specialist', 'HRBP', 'Talent Recruiter'],
        'Marketing': ['Content Marketer', 'Growth Lead', 'SEO Specialist'],
        'Finance': ['Financial Analyst', 'Accountant', 'Finance Manager']
    }
    
    data = []
    for i in range(1, n + 1):
        dept = np.random.choice(depts, p=[0.30, 0.22, 0.18, 0.10, 0.10, 0.10])
        role = np.random.choice(roles[dept])
        salary = np.random.randint(50000, 180000)
        attrition = np.random.choice(['Yes', 'No'], p=[0.14, 0.86])
        tenure = np.random.randint(1, 16)
        overtime = np.random.choice(['Yes', 'No'], p=[0.32, 0.68])
        compa_ratio = np.random.uniform(0.75, 1.25)
        enps = np.random.randint(-100, 100)
        
        data.append({
            'Employee_ID': f'EMP-{i:04d}',
            'Department': dept,
            'Role': role,
            'Salary': salary,
            'Attrition': attrition,
            'Years_At_Company': tenure,
            'OverTime': overtime,
            'Compa_Ratio': round(compa_ratio, 2),
            'eNPS_Score': enps
        })
    return pd.DataFrame(data)

df = load_executive_dataset()

# Global Sidebar Control with Clean Defaults
st.sidebar.markdown("## 🎛️ Executive Filters")
selected_depts = st.sidebar.multiselect("Department", options=df['Department'].unique(), default=['Engineering', 'Sales'])
selected_ot = st.sidebar.multiselect("Overtime Status", options=['Yes', 'No'], default=['Yes', 'No'])
salary_range = st.sidebar.slider("Salary Range ($)", int(df['Salary'].min()), int(df['Salary'].max()), (int(df['Salary'].min()), int(df['Salary'].max())))

# Sidebar Search Box for Employee ID
st.sidebar.markdown("---")
search_query = st.sidebar.text_input("🔍 Search Employee ID", placeholder="e.g. EMP-0045")

# Filtering Logic
filtered_df = df[(df['Department'].isin(selected_depts)) & (df['Salary'].between(salary_range[0], salary_range[1]))]
if selected_ot:
    filtered_df = filtered_df[filtered_df['OverTime'].isin(selected_ot)]

# Apply Search Filter if entered
if search_query:
    filtered_df = filtered_df[filtered_df['Employee_ID'].str.contains(search_query, case=False, na=False)]

# Dynamic Alert Banner if Attrition is high
if len(filtered_df) > 0:
    current_att_rate = (filtered_df['Attrition'] == 'Yes').mean() * 100
    if current_att_rate > 15.0:
        st.warning(f"⚠️ **High Attrition Alert:** Current filtered segment shows an attrition rate of {current_att_rate:.1f}%, which is above the 15% threshold.")

# Executive Top KPIs - Balanced 2 Rows
r1_c1, r1_c2, r1_c3 = st.columns(3)
with r1_c1:
    st.metric("Active Headcount", f"{len(filtered_df):,}")
with r1_c2:
    att_rate = (filtered_df['Attrition'] == 'Yes').mean() * 100 if len(filtered_df) > 0 else 0
    st.metric("Attrition Rate", f"{att_rate:.1f}%", delta="-1.5% YoY", delta_color="inverse")
with r1_c3:
    avg_salary = filtered_df['Salary'].mean() if len(filtered_df) > 0 else 0
    st.metric("Avg Salary", f"${avg_salary:,.0f}")

st.markdown("<div style='margin: 10px 0;'></div>", unsafe_allow_html=True)

r2_c1, r2_c2, r2_c3 = st.columns(3)
with r2_c1:
    exited_cnt = (filtered_df['Attrition'] == 'Yes').sum()
    turnover_cost = exited_cnt * avg_salary * 1.5 if len(filtered_df) > 0 else 0
    st.metric("Est. Turnover Cost", f"${turnover_cost/1e6:.2f}M", delta_color="inverse")
with r2_c2:
    avg_compa = filtered_df['Compa_Ratio'].mean() * 100 if len(filtered_df) > 0 else 0
    st.metric("Avg Compa-Ratio", f"{avg_compa:.1f}%")
with r2_c3:
    avg_enps = filtered_df['eNPS_Score'].mean() if len(filtered_df) > 0 else 0
    st.metric("Workforce eNPS", f"{avg_enps:.0f}")

st.markdown("---")

# Visual Layer 1: Treemap & Grouped Attrition
col1, col2 = st.columns([3, 2])
with col1:
    st.subheader("🗺️ Headcount Distribution Treemap")
    if len(filtered_df) > 0:
        fig_tree = px.treemap(filtered_df, path=['Department', 'Role'], values='Salary',
                              color='Attrition', color_discrete_map={'Yes': '#ef553b', 'No': '#00cc96'},
                              template='plotly_white')
        fig_tree.update_layout(margin=dict(t=10, l=10, r=10, b=10))
        st.plotly_chart(fig_tree, use_container_width=True)
        st.caption("💡 *Box size represents Total Payroll spend; Color indicates Attrition Status.*")
    else:
        st.warning("No data available for the selected filters.")

with col2:
    st.subheader("🚨 Attrition by Department & Overtime")
    if len(filtered_df) > 0:
        attr_ot = filtered_df.groupby(['Department', 'OverTime', 'Attrition']).size().reset_index(name='Count')
        fig_bar = px.bar(attr_ot, x='Department', y='Count', color='Attrition',
                         barmode='group', facet_col='OverTime', template='plotly_white',
                         color_discrete_map={'Yes': '#ef553b', 'No': '#1f77b4'})
        fig_bar.update_layout(showlegend=True, margin=dict(t=30, l=10, r=10, b=10))
        st.plotly_chart(fig_bar, use_container_width=True)
    else:
        st.warning("No data available.")

st.markdown("---")

# Data Table & 📥 CSV Download Button Header
col_t1, col_t2 = st.columns([3, 1])
with col_t1:
    st.subheader("📋 Filtered Workforce Directory")
with col_t2:
    if len(filtered_df) > 0:
        csv_data = filtered_df.to_csv(index=False).encode('utf-8')
        st.download_button(
            label="📥 Export to CSV",
            data=csv_data,
            file_name="filtered_workforce_data.csv",
            mime="text/csv",
            use_container_width=True
        )

st.dataframe(filtered_df, use_container_width=True, height=300)