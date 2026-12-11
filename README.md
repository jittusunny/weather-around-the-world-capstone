# Weather Around the World Capstone

A web scraping, data analysis, and interactive dashboard project using Python, Selenium, Pandas, SQLite, Streamlit, and Plotly.

## Project Overview

This project collects weather information from cities around the world using Selenium. The scraped data is cleaned and transformed using Pandas, analyzed, and stored in a SQLite database.

An interactive dashboard built with Streamlit and Plotly allows users to explore weather information through charts and filters.

## Data Cleaning and Transformation

The cleaning process:
- Identifies missing values and duplicate rows.
- Removes incomplete weather records.
- Converts Temperature and Wind columns into numeric values.
- Saves the cleaned data into `weather_data_cleaned.csv`.

## Database

The project uses SQLite to store the raw and cleaned weather data in separate tables.

- `raw_weather`: Stores the original scraped weather data.
- `cleaned_weather`: Stores the cleaned and transformed weather data.

The database is saved in `weather.db`.

## Setup and Installation

### 1. Clone the repository

```bash
git clone https://github.com/jittusunny/weather-around-the-world-capstone.git
cd weather-around-the-world-capstone
```

### 2. Create and activate a virtual environment

```bash
python3 -m venv .venv
source .venv/bin/activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

Google Chrome is required for Selenium browser automation.

## Run the Project

Run the scripts in this order:

```bash
python inspect_site.py
python scraper.py
python clean_data.py
python database.py
python analyze_data.py
```

### Script Descriptions

- `inspect_site.py`: Examines the weather website structure.
- `scraper.py`: Collects weather data using Selenium and saves it to `weather_data_raw.csv`.
- `clean_data.py`: Cleans the raw data and saves `weather_data_cleaned.csv`.
- `database.py`: Imports raw and cleaned CSV data into separate SQLite tables.
- `analyze_data.py`: Analyzes the cleaned weather data and displays visualizations.
- `app.py`: Runs the interactive Streamlit weather dashboard.

## Interactive Weather Dashboard

The project includes an interactive dashboard built using Streamlit and Plotly.

The dashboard reads weather data from the `cleaned_weather` table in the SQLite database (`weather.db`).

### Dashboard Features

- Summary metrics showing total cities, average temperature, and average wind speed.
- Country dropdown filter.
- Temperature range slider.
- Average temperature by country bar chart.
- Temperature distribution histogram.
- Temperature vs. wind speed scatter plot.
- Interactive weather data table.

The charts and data table update based on the selected filters.

### Run the Dashboard

After the database has been created, run:

```bash
streamlit run app.py
```

Open the local URL displayed in the terminal, usually:

`http://localhost:8501`

## Project Files

- `scraper.py`
- `inspect_site.py`
- `clean_data.py`
- `database.py`
- `analyze_data.py`
- `app.py`
- `weather_data_raw.csv`
- `weather_data_cleaned.csv`
- `weather.db`
- `requirements.txt`

## Pagination

The weather website displays the available city weather information in a single table on the page. The scraper collects all available rows from this table. Pagination was not required for this particular webpage.
## Dashboard Screenshot

The screenshot below shows the interactive Streamlit dashboard, including summary metrics, filters, and visualizations.

![Weather Around the World Streamlit Dashboard](screenshots/dashboard.png)
