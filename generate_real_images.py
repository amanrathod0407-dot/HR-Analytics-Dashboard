import os
import plotly.express as px
import plotly.graph_objects as go
import numpy as np

os.makedirs("images", exist_ok=True)

# Generate dummy dataset same as app
np.random.seed(42)
n = 200
depts = ['Engineering', 'Sales', 'Research & Development', 'Human Resources', 'Marketing', 'Finance']
data = []
for i in range(1, n + 1):
    dept = np.random.choice(depts)
    salary = np.random.randint(50000, 180000)
    attrition = np.random.choice(['Yes', 'No'], p=[0.15, 0.85])
    data.append({'Department': dept, 'Salary': salary, 'Attrition': attrition, 'Employee_ID': f'EMP-{i:04d}'})

import pandas as pd
df = pd.DataFrame(data)

# 1. Dashboard Preview Image (Treemap)
fig1 = px.treemap(df, path=['Department', 'Employee_ID'], values='Salary',
                  color='Attrition', color_discrete_map={'Yes': '#ef553b', 'No': '#00cc96'},
                  template='plotly_white', title="<b>Executive Workforce & HR Command Center - Headcount Distribution</b>")
fig1.update_layout(margin=dict(t=50, l=25, r=25, b=25), font=dict(family="Inter, sans-serif", size=14))
fig1.write_image("images/hr_dashboard_preview.png", width=1200, height=630)

# 2. Attrition Analysis Image (Bar Chart)
attr_counts = df.groupby(['Department', 'Attrition']).size().reset_index(name='Count')
fig2 = px.bar(attr_counts, x='Department', y='Count', color='Attrition', barmode='group',
              template='plotly_white', title="<b>Attrition Risk Breakdown by Department</b>",
              color_discrete_map={'Yes': '#ef553b', 'No': '#1f77b4'})
fig2.update_layout(margin=dict(t=50, l=25, r=25, b=25), font=dict(family="Inter, sans-serif", size=14))
fig2.write_image("images/attrition_analysis.png", width=1200, height=630)

# 3. Salary Trends Image (Box Plot / Distribution)
fig3 = px.box(df, x='Department', y='Salary', color='Department',
              template='plotly_white', title="<b>Salary & Compensation Distribution Trends</b>")
fig3.update_layout(margin=dict(t=50, l=25, r=25, b=25), font=dict(family="Inter, sans-serif", size=14), showlegend=False)
fig3.write_image("images/salary_trends.png", width=1200, height=630)

print("✨ Professional Dashboard UI images successfully generated in 'images/' folder!")