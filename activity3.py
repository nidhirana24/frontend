import streamlit as st
import pandas as pd
import numpy as np
#Optional mapping support
import plotly.express as px
st.title("Data Visualization Mastery")

tab1,tab2,tab3=st.tabs(["Dynamic Data Viewer","KPI Scoreboard","Choropleth Map"])

#Dynamic Data Viewer- -----Tab1-----
with tab1:
    st.subheader("Dynamic Data Viewer - Filter and Visualize Data")

    #Sample dataset - synthetic stock-like data
    np.random.seed(42)
    dates= pd.date_range("2020-01-01",periods=100)
    df= pd.DataFrame({"Date":dates,"Stock_Price":np.random.normal(200,15,100).cumsum(),})

    st.dataframe(df,use_container_width=True)

    #slider filter by index (acts like year filter)
    st.markdown("### Filter by Date Range")
    start,end=st.slider("Select Range:",0,len(df)-1,(0,len(df)-1),key="slider_range")

    filtered_df=df.iloc[start:end+1]

    st.line_chart(filtered_df.set_index("Date"))

    st.caption("Use the slider to filter data dynamically and see the chart update instantly.")

    