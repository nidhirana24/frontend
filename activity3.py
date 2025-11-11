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

#KPI Scoreboard
#---------Tab2----------
with tab2:
    st.subheader("KPI Scoreboard -Business Metrics Overview")

    #Example dataset: Monthly sales
    months= pd.date_range("2024-01-01",periods=6,freq="M")
    sales=np.random.randint(40000,90000,size=6)
    df_sales=pd.DataFrame({"Month":months,"Sales":sales})
    df_sales["Growth"]=df_sales["Sales"].pct_change().fillna(0)

    st.dataframe(df_sales,use_container_width=True)

    #Calculate metrics
    total_sales=int(df_sales["Sales"].sum())
    avg_sales=int(df_sales["Sales"].mean())
    growth_rate=round(df_sales["Growth"].iloc[-1] * 100,2)
    best_month = df_sales.loc[df_sales["Sales"].idxmax(), "Month"].strftime("%b %Y")

    #Arrange in columns
    col1,col2,col3,col4=st.columns(4)
    with col1:
        st.metric("Total Sales",f"${total_sales:,}")

    with col2:
        st.metric("Latest Growth",f"{growth_rate}%",delta=f"{growth_rate-5:+.2f}% vs prev.")

    with col3:
        st.metric("Average monthly Sales",f"${avg_sales:,}")
    
    with col4:
        st.metric("Best Month",best_month)

    st.caption("`st.metric()` clearly communicates KPIs with up/down deltas and trend cues.")

#Choropleth Map
#------------Tab 3------------
with tab3:
    st.subheader("Geographical Visualization - Choropleth/Map")

    st.markdown("""
Visualize location-based data such as city-wise performance, regional user density, or population.  
Below is a simulated dataset of city coordinates and sales.
""")
    #Sample geo data
    city_data=pd.DataFrame({
        "City":["Delhi","Mumbai","Bangalore","Chennai"],
        "Latitude":[28.6139, 19.0760, 12.9716, 13.0827],
        "Longitude":[77.2090, 72.8777, 77.5946, 80.2707],
        "Sales": np.random.randint(30000,90000,6)
    })

    #Simple map (built-in)
    st.map(city_data.rename(columns={"Latitude":"lat","Longitude":"lon"}))

    st.markdown("### Or view as an interactive Plotly map:")

    fig=px.scatter_mapbox(
        city_data,
        lat="Latitude",
        lon="Longitude",
        size="Sales",
        color="Sales",
        hover_name="City",
        color_continous_scale=px.colors.cyclical.IceFire,
        zoom=4,
        height=500,
        title="Sales Distribution Across Indian Cities"
    )

    fig.update_layout(mapbox_style="open-street-map",margin={"r":0,"t":40,"l":0,"b":0})
    st.plotly_chart(fig,use_container_width=True)

    st.caption("Geographical views give context to performance or user data -especially useful in real-world dashboards.")