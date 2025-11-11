import streamlit as st
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

#Page Configuration
st.set_page_config(page_title="Bug Report Dashboard")
st.title("Simple Bug Report Dashboard")
st.markdown("""
A lightweight interactive dashboard to visualize bug reports,  
track priorities and status distribution — a precursor to your Bug Triage project.
""")

#Data Source 
#Either load from CSV or define inline (for demo)
bug_data= pd.DataFrame({
    "ID": range(1,11),
    "Title":[
        "Login button not working","Slow dashboard load","Crash on submit","Typo in About page","Session timeout issue", "Notification not showing",
        "Dark mode color bug", "Data mismatch in report", "Search function freeze",
        "Missing tooltip on icons"
    ],
    "Priority":["High", "Medium", "High", "Low", "High", "Medium", "Low", "High", "Medium", "Low"],
    "Status":["New", "In Progress", "Closed", "New", "In Progress", "Closed", "New", "Closed", "In Progress", "New"],
    "Date Reported": pd.date_range("2024-10-01",periods=10,freq="D"),
    "Assignee":["Nidhi", "Ravi", "Amit", "Priya", "Nidhi", "Ravi", "Amit", "Priya", "Nidhi", "Amit"]
})

#Sidebar filter
st.sidebar.header("Filter Bugs")
priority_filter=st.sidebar.selectbox("Select Priority",options=["All","High","Medium","Low"],index=0,help="Filter the dashboard by bug priority")

#Filter Logic
if priority_filter=="All":
    filtered_data=bug_data

else:
    filtered_data=bug_data[bug_data["Priority"]==priority_filter]

#KPI METRICS
total_bugs=len(filtered_data)
new_bugs=(filtered_data["Status"]=="New").sum()
high_priority=(filtered_data["Priority"]=="High").sum()

col1,col2,col3=st.columns(3)
with col1:
    st.metric("Total Bugs",total_bugs)

with col2:
    st.metric("New Bugs",new_bugs)

with col3:
    st.metric("High Priority Bugs",high_priority)

st.markdown("---")

#Visualization
st.subheader("Bug Status Distribution")

status_counts=filtered_data["Status"].value_counts().reset_index()
status_counts.columns=["Status","Count"]

fig,ax=plt.subplots()
ax.bar(status_counts["Status"],status_counts["Count"])
ax.set_xlabel("Status")
ax.set_ylabel("Count")
ax.set_title("Bug by Status")
st.pyplot(fig)

st.markdown("---")

#Data Table
st.subheader("Bug Report Table")
st.dataframe(filtered_data,use_container_width=True)

st.caption("""
Use the sidebar to filter by Priority.  
All metrics, charts, and data updates instantly to reflect your selection.
""")