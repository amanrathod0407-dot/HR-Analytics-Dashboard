import streamlit as st
import pandas as pd
import plotly.express as px
import numpy as np

st.set_page_config(page_title="Professional HR Analytics Hub", layout="wide")

@st.cache_data
def load_data():
    np.random.seed(42)
    n = 1000
    depts = ["Engineering", "Sales", "HR", "Marketing", "Finance"]
    return pd.DataFrame({
        "Emp_ID": [f"EMP-{i:04d}" for i in range(1, n + 1)],
        "Department": np.random.choice(depts, n),
        "Salary": np.random.randint(40000, 150000, n),
        "Attrition": np.random.choice(["Yes", "No"], n, p=[0.15, 0.85]),
        "Years_At_Company": np.random.randint(1, 15, n),
        "Job_Satisfaction": np.random.randint(1, 6, n),
        "Performance_Rating": np.random.choice(["Low", "Medium", "High", "Outstanding"], n, p=[0.1, 0.4, 0.3, 0.2]),
        "Age": np.random.randint(22, 60, n)
    })

df = load_data()

# Sidebar Navigation
st.sidebar.title("HR Analytics Navigation")
page = st.sidebar.radio("Select Page", ["Overview Dashboard", "Employee Demographics", "Performance & Satisfaction"])

if page == "Overview Dashboard":
    st.title("Professional HR Analytics Hub - Overview")
    st.markdown("---")

    c1, c2, c3, c4 = st.columns(4)
    c1.metric("Total Employees", len(df))

    att_rate = (df['Attrition'] == 'Yes').mean() * 100
    c2.metric("Attrition Rate", f"{att_rate:.1f}%")

    avg_sal = df['Salary'].mean()
    c3.metric("Avg Salary", f"${avg_sal:,.0f}")

    avg_tenure = df['Years_At_Company'].mean()
    c4.metric("Avg Tenure", f"{avg_tenure:.1f} Yrs")

    st.markdown("---")
    col1, col2 = st.columns(2)

    with col1:
        dept_attr = df.groupby(["Department", "Attrition"]).size().reset_index(name="Count")
        fig1 = px.bar(dept_attr, x="Department", y="Count", color="Attrition", barmode="group", title="Department Wise Attrition")
        st.plotly_chart(fig1, use_container_width=True)

    with col2:
        fig2 = px.box(df, x="Department", y="Salary", color="Department", title="Salary Distribution by Dept")
        st.plotly_chart(fig2, use_container_width=True)

    st.dataframe(df.head(50), use_container_width=True)

elif page == "Employee Demographics":
    st.title("Employee Demographics & Distribution")
    st.markdown("---")

    col1, col2 = st.columns(2)
    with col1:
        fig_age = px.histogram(df, x="Age", nbins=20, title="Age Distribution of Employees", color_discrete_sequence=["indianred"])
        st.plotly_chart(fig_age, use_container_width=True)

    with col2:
        dept_counts = df["Department"].value_counts().reset_index()
        dept_counts.columns = ["Department", "Count"]
        fig_dept = px.pie(dept_counts, names="Department", values="Count", title="Department-wise Headcount Share", hole=0.4)
        st.plotly_chart(fig_dept, use_container_width=True)

    fig_tenure = px.scatter(df, x="Years_At_Company", y="Salary", color="Department", title="Salary vs Years at Company", opacity=0.7)
    st.plotly_chart(fig_tenure, use_container_width=True)

elif page == "Performance & Satisfaction":
    st.title("Performance & Job Satisfaction Analysis")
    st.markdown("---")

    col1, col2 = st.columns(2)
    with col1:
        perf_counts = df["Performance_Rating"].value_counts().reset_index()
        perf_counts.columns = ["Rating", "Count"]
        fig_perf = px.bar(perf_counts, x="Rating", y="Count", title="Performance Rating Breakdown", color="Rating")
        st.plotly_chart(fig_perf, use_container_width=True)

    with col2:
        sat_counts = df["Job_Satisfaction"].value_counts().sort_index().reset_index()
        sat_counts.columns = ["Satisfaction_Level", "Count"]
        fig_sat = px.bar(sat_counts, x="Satisfaction_Level", y="Count", title="Job Satisfaction Score (1 to 5)", color="Satisfaction_Level")
        st.plotly_chart(fig_sat, use_container_width=True)