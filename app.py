
import streamlit as st
import pandas as pd
import sqlite3
import plotly.express as px


# Set up the dashboard page
st.set_page_config(
    page_title="Weather Around the World",
    page_icon="🌎",
    layout="wide"
)


# Load weather data from SQLite database
@st.cache_data
def load_data():
    conn = sqlite3.connect("weather.db")

    df = pd.read_sql_query(
        "SELECT * FROM cleaned_weather",
        conn
    )

    conn.close()

    return df


# Store the loaded data in a DataFrame
df = load_data()


# Dashboard title and introduction
st.title("🌎 Weather Around the World")

st.write(
    "Explore current weather conditions, temperatures, "
    "and wind speeds across cities around the world."
)


# Display summary metrics
st.subheader("Weather Summary")

col1, col2, col3 = st.columns(3)

col1.metric(
    "Total Cities",
    df["City"].nunique()
)

col2.metric(
    "Average Temperature",
    f"{df['Temperature'].mean():.1f} °F"
)

col3.metric(
    "Average Wind Speed",
    f"{df['Wind'].mean():.1f}"
)


# Sidebar filters
st.sidebar.header("Filter Weather Data")

# Country filter
countries = ["All Countries"] + sorted(df["Country"].unique().tolist())

selected_country = st.sidebar.selectbox(
    "Select a Country",
    countries
)

# Temperature filter
min_temp = int(df["Temperature"].min())
max_temp = int(df["Temperature"].max())

selected_temp = st.sidebar.slider(
    "Select Temperature Range (°F)",
    min_value=min_temp,
    max_value=max_temp,
    value=(min_temp, max_temp)
)

# Apply filters
filtered_df = df.copy()

if selected_country != "All Countries":
    filtered_df = filtered_df[
        filtered_df["Country"] == selected_country
    ]

filtered_df = filtered_df[
    (filtered_df["Temperature"] >= selected_temp[0]) &
    (filtered_df["Temperature"] <= selected_temp[1])
]

# Display number of matching records
st.write(f"Showing {len(filtered_df)} weather records.")


# Visualization 1: Average temperature by country
st.subheader("🌡️ Average Temperature by Country")

if not filtered_df.empty:

    country_temp = (
        filtered_df.groupby("Country")["Temperature"]
        .mean()
        .reset_index()
    )

    country_temp = country_temp.sort_values(
        by="Temperature",
        ascending=False
    )

    fig1 = px.bar(
        country_temp,
        x="Country",
        y="Temperature",
        title="Average Temperature in Each Country",
        labels={
            "Country": "Country",
            "Temperature": "Average Temperature (°F)"
        }
    )

    st.plotly_chart(fig1, width="stretch")

else:
    st.warning("No weather records match your filters.")


# Visualization 2: Temperature distribution
st.subheader("📊 Temperature Distribution")

if not filtered_df.empty:

    fig2 = px.histogram(
        filtered_df,
        x="Temperature",
        nbins=15,
        title="Distribution of Temperatures Across Cities",
        labels={
            "Temperature": "Temperature (°F)",
            "count": "Number of Cities"
        }
    )

    st.plotly_chart(fig2, width="stretch")

else:
    st.info("No data available for the selected filters.")


# Visualization 3: Temperature vs. Wind Speed
st.subheader("💨 Temperature vs. Wind Speed")

if not filtered_df.empty:

    fig3 = px.scatter(
        filtered_df,
        x="Temperature",
        y="Wind",
        color="Condition",
        hover_name="City",
        title="Relationship Between Temperature and Wind Speed",
        labels={
            "Temperature": "Temperature (°F)",
            "Wind": "Wind Speed (mph)",
            "Condition": "Weather Condition"
        }
    )

    st.plotly_chart(fig3, width="stretch")

else:
    st.info("No data available for the selected filters.")


# Display filtered weather data
st.subheader("🌍 Weather Data by City")

st.dataframe(
    filtered_df,
    width="stretch"
)
