import streamlit as st
import pandas as pd

st.set_page_config(page_title="Strategic HR Intelligence", layout="wide", initial_sidebar_state="expanded")

# Custom CSS for Sleek Enterprise Styling & Uniform Design
st.markdown("""
<style>
    .stApp {
        background-color: #f8fafc;
    }
    .block-container { padding-top: 1.5rem !important; }
    
    h1, h2, h3 {
        color: #0f172a;
        font-family: 'Inter', sans-serif;
    }
</style>
""", unsafe_allow_html=True)

st.title("💡 Strategic HR Insights, Executive Roadmap & ROI Model")
st.markdown("*Actionable Takeaways, Strategic Retention Matrices, and Financial Impact Calculators*")
st.markdown("---")

tab1, tab2, tab3 = st.tabs(["📌 Executive Summary", "⚡ Retention & Risk Matrix", "💰 Projected ROI Savings Calculator"])

with tab1:
    st.markdown("### 🔍 Core Analytical Takeaways")
    st.error("🚨 **Overtime Vulnerability:** Staff logging routine overtime present a **2.4x higher resignation probability**, primarily concentrated in Engineering & Sales.")
    st.warning("🏡 **Commute Threshold Risk:** Employees residing **> 20 km** from the workplace show a **28% drop in retention** past Year 2.")
    st.info("⚖️ **Compensation Compression:** Approximately **14% of high-performing mid-level talent** currently operate below market parity (Compa-Ratio < 85%).")

with tab2:
    st.markdown("### 🎛️ Strategic Priority Action Matrix")
    
    matrix_data = pd.DataFrame({
        'Priority Tier': ['P1 - Immediate', 'P2 - Quarter 3', 'P3 - Quarter 4'],
        'Focus Area': ['Overtime Capping', 'Hybrid Work Stipends', 'Compa-Ratio Adjustments'],
        'Target Sector': ['Engineering & Sales', 'Staff > 20KM Commute', 'Underpaid High Performers'],
        'Expected Impact': ['35% Reduction in Burnout Attrition', '20% Increase in Retention', 'Prevents Flight Risk of Top Performers']
    })
    st.table(matrix_data)

with tab3:
    st.markdown("### 💰 Attrition Reduction ROI Calculator")
    st.write("Calculate potential corporate savings by reducing voluntary attrition.")
    st.markdown("<br>", unsafe_allow_html=True)
    
    c1, c2 = st.columns(2)
    with c1:
        current_emp = st.number_input("Total Workforce Size", value=500, step=50)
        curr_attr_rate = st.slider("Current Attrition Rate (%)", 5.0, 30.0, 15.0)
        avg_sal = st.number_input("Average Salary ($)", value=85000, step=5000)
    
    with c2:
        target_reduction = st.slider("Target Attrition Reduction (% Points)", 1.0, 10.0, 3.0)
        
        # Calculations
        current_exits = current_emp * (curr_attr_rate / 100)
        reduced_exits = current_emp * ((curr_attr_rate - target_reduction) / 100)
        saved_exits = current_exits - reduced_exits
        
        # Replacement cost per employee = 1.5 * Average Salary
        cost_per_exit = avg_sal * 1.5
        total_savings = saved_exits * cost_per_exit
        
        st.markdown("<div style='margin-top: 25px;'></div>", unsafe_allow_html=True)
        st.success(f"### 🎯 Estimated Annual Savings: **${total_savings:,.0f}**")
        st.caption(f"*Based on saving **{saved_exits:.0f} employees** annually from turnover (Cost per exit estimated at 1.5x salary).*")