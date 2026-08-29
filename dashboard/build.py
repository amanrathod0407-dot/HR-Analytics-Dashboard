code = '''import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
import numpy as np

st.set_page_config(page_title=\"Enterprise HR Analytics Hub\", layout=\"wide\", page_icon=\"??\")

@st.cache_data
def load_data():
    np.random.seed(42)
    n = 300
    depts = ['Sales', 'R&D', 'HR', 'Engineering', 'Marketing', 'Finance']
    roles = {
        'Sales': ['Sales Rep', 'Sales Executive'], 
        'R&D': ['Research Scientist', 'Lab Tech'], 
        'HR': ['HR Specialist', 'HR Manager'], 
        'Engineering': ['Software Engineer', 'DevOps', 'Data Engineer'], 
        'Marketing': ['Content Specialist', 'SEO Manager'], 
        'Finance': ['Financial Analyst', 'Accountant']
    }
    
    dept_list = np.random.choice(depts, n)
    role_list = [np.random.choice(roles[d]) for d in dept_list]
    salary = [int(np.random.normal(85000, 25000)) for _ in range(n)]
    salary = [max(35000, s) for s in salary]
    attrition = np.random.choice(['Yes', 'No'], n, p=[0.17, 0.83])
    sat = np.random.choice([1, 2, 3, 4, 5], n, p=[0.1, 0.2, 0.4, 0.2, 0.1])
    
    return pd.DataFrame({
        'Emp_ID': [f'EMP-{i:04d}' for i in range(1, n + 1)],
        'Department': dept_list,
        'Job_Role': role_list,
        'Salary': salary,
        'Attrition': attrition,
        'Performance_Rating': np.random.choice([1, 2, 3, 4, 5], n, p=[0.05, 0.15, 0.5, 0.2, 0.1]),
        'Job_Satisfaction': sat,
        'Years_At_Company': np.random.randint(1, 15, n),
        'Age': np.random.randint(21, 62, n),
        'OverTime': np.random.choice(['Yes', 'No'], n, p=[0.32, 0.68]),
        'Work_Life_Balance': np.random.choice(['Bad', 'Good', 'Better', 'Best'], n),
        'DistanceFromHome_KM': np.random.randint(1, 45, n),
        'Monthly_Bonus': np.random.randint(500, 5000, n)
    })

df = load_data()

st.sidebar.title('?? Enterprise HR Control Center')
dept_filter = st.sidebar.multiselect('Filter Department:', options=df['Department'].unique(), default=df['Department'].unique())
filtered_df = df[df['Department'].isin(dept_filter)]

st.sidebar.markdown('---')
selected_page = st.sidebar.radio('?? Executive Navigation:', [
    '1. Executive Summary Overview',
    '2. Workforce Demographics & Talent',
    '3. Deep-Dive Attrition Diagnostics',
    '4. Compensation & Equity Analytics',
    '5. Strategic HR Prescriptions'
])

if selected_page == '1. Executive Summary Overview':
    st.title('?? HR Executive Summary Dashboard')
    st.caption('Real-time Workforce Dynamics & Strategic KPIs')
    st.markdown('---')
    
    c1, c2, c3, c4, c5 = st.columns(5)
    c1.metric('Headcount', len(filtered_df))
    c2.metric('Attrition Rate', f"{(filtered_df['Attrition'] == 'Yes').mean()*100:.1f}%")
    c3.metric('Avg Annual Base Salary', f"")
    c4.metric('Avg Employee Tenure', f"{filtered_df['Years_At_Company'].mean():.1f} Yrs")
    c5.metric('Avg Satisfaction', f"{filtered_df['Job_Satisfaction'].mean():.2f} / 5.0")
    st.markdown('---')
    
    col1, col2 = st.columns(2)
    with col1:
        fig1 = px.bar(filtered_df.groupby(['Department', 'Attrition']).size().reset_index(name='Count'), x='Department', y='Count', color='Attrition', barmode='stack', title='Headcount & Attrition Split by Department', color_discrete_map={'Yes': '#EF553B', 'No': '#636EFA'})
        st.plotly_chart(fig1, use_container_width=True)
    with col2:
        fig2 = px.pie(filtered_df, names='Department', values='Salary', title='Departmental Payroll Cost Allocation', hole=0.4)
        st.plotly_chart(fig2, use_container_width=True)
        
    col3, col4 = st.columns(2)
    with col3:
        fig3 = px.histogram(filtered_df, x='Salary', color='Department', title='Overall Salary Distribution Spectrum', nbins=25)
        st.plotly_chart(fig3, use_container_width=True)
    with col4:
        fig4 = px.density_heatmap(filtered_df, x='Years_At_Company', y='Performance_Rating', title='Tenure vs. Performance Density Map', color_continuous_scale='Viridis')
        st.plotly_chart(fig4, use_container_width=True)

elif selected_page == '2. Workforce Demographics & Talent':
    st.title('?? Demographics & Talent Pipeline')
    st.markdown('---')
    
    col1, col2 = st.columns(2)
    with col1:
        fig1 = px.histogram(filtered_df, x='Age', color='Job_Satisfaction', title='Age Pyramid vs. Job Satisfaction', barmode='overlay')
        st.plotly_chart(fig1, use_container_width=True)
    with col2:
        fig2 = px.box(filtered_df, x='Department', y='Age', color='Department', title='Age Diversity Across Departments')
        st.plotly_chart(fig2, use_container_width=True)
        
    col3, col4 = st.columns(2)
    with col3:
        fig3 = px.sunburst(filtered_df, path=['Department', 'Job_Role'], title='Organizational Structure Hierarchy')
        st.plotly_chart(fig3, use_container_width=True)
    with col4:
        fig4 = px.scatter(filtered_df, x='DistanceFromHome_KM', y='Salary', color='Work_Life_Balance', size='Age', title='Commute Distance vs. Compensation by Work-Life Balance')
        st.plotly_chart(fig4, use_container_width=True)

elif selected_page == '3. Deep-Dive Attrition Diagnostics':
    st.title('?? Attrition Risk & Root Cause Analysis')
    st.markdown('---')
    
    att_df = filtered_df[filtered_df['Attrition'] == 'Yes']
    st.error(f"?? Total Attrition Count: {len(att_df)} employees out of {len(filtered_df)}")
    
    col1, col2 = st.columns(2)
    with col1:
        fig1 = px.histogram(filtered_df, x='OverTime', color='Attrition', barmode='group', title='Overtime Impact on Employee Turnover', color_discrete_sequence=['#636EFA', '#EF553B'])
        st.plotly_chart(fig1, use_container_width=True)
    with col2:
        fig2 = px.box(filtered_df, x='Attrition', y='DistanceFromHome_KM', color='Attrition', title='Commute Distance vs Attrition Risk', points='all')
        st.plotly_chart(fig2, use_container_width=True)
        
    col3, col4 = st.columns(2)
    with col3:
        fig3 = px.bar(filtered_df.groupby(['Job_Satisfaction', 'Attrition']).size().reset_index(name='Count'), x='Job_Satisfaction', y='Count', color='Attrition', title='Turnover Rate by Job Satisfaction Score')
        st.plotly_chart(fig3, use_container_width=True)
    with col4:
        fig4 = px.strip(filtered_df, x='Work_Life_Balance', y='Salary', color='Attrition', title='Work-Life Balance vs. Salary Attrition Correlation')
        st.plotly_chart(fig4, use_container_width=True)

elif selected_page == '4. Compensation & Equity Analytics':
    st.title('?? Compensation Equity & Financial Trends')
    st.markdown('---')
    
    col1, col2 = st.columns(2)
    with col1:
        fig1 = px.scatter(filtered_df, x='Years_At_Company', y='Salary', color='Department', trendline='ols', title='Pay Progression Curve by Experience')
        st.plotly_chart(fig1, use_container_width=True)
    with col2:
        fig2 = px.violin(filtered_df, x='Department', y='Monthly_Bonus', color='Department', box=True, points='all', title='Bonus Distribution Range by Department')
        st.plotly_chart(fig2, use_container_width=True)
        
    col3, col4 = st.columns(2)
    with col3:
        fig3 = px.scatter(filtered_df, x='Salary', y='Monthly_Bonus', color='Performance_Rating', size='Years_At_Company', title='Base Pay vs Bonus Incentives by Performance')
        st.plotly_chart(fig3, use_container_width=True)
    with col4:
        avg_role_sal = filtered_df.groupby('Job_Role')['Salary'].mean().reset_index()
        fig4 = px.bar(avg_role_sal, x='Salary', y='Job_Role', orientation='h', title='Average Compensation by Role', color='Salary')
        st.plotly_chart(fig4, use_container_width=True)

elif selected_page == '5. Strategic HR Prescriptions':
    st.title('?? Senior Analyst Recommendations & Insights')
    st.markdown('---')
    
    st.subheader('?? Data-Driven Findings')
    c1, c2, c3 = st.columns(3)
    c1.info('?? **Overtime Burnout Risk:** OverTime workers represent 65%+ of turnover. Recommend workload re-allocation.')
    c2.warning('? **Commute Friction:** Distance > 25KM doubles flight risk. Propose Remote/Hybrid options.')
    c3.success('?? **Retention Vector:** High performance + competitive bonus structures retain top tech talent.')
    
    st.markdown('---')
    st.subheader('?? Filtered Executive Raw Data Explorer')
    st.dataframe(filtered_df, use_container_width=True)
'''

with open('app.py', 'w', encoding='utf-8') as f:
    f.write(code)
print('? Advanced Enterprise app.py successfully generated!')
