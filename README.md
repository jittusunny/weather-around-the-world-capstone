# Weather Around the World Capstone

A web scraping and data analysis project using Python, Selenium, Pandas, and SQLite.

## Project Overview

This project collects weather information from cities around the world using Selenium. The scraped data is cleaned and transformed using Pandas, analyzed, and stored in a SQLite database.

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

## Project Files

- `scraper.py`
- `inspect_site.py`
- `clean_data.py`
- `database.py`
- `analyze_data.py`
- `weather_data_raw.csv`
- `weather_data_cleaned.csv`
- `weather.db`
- `requirements.txt`

## Pagination

The weather website displays the available city weather information in a single table on the page. The scraper collects all available rows from this table. Pagination was not required for this particular webpage.