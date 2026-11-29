# weather-around-the-world-capstone
Web scraping capstone project using Selenium, Python, SQLite, and Streamlit.
Pagination
The weather website displays the available city weather information in a single table on the page. The scraper collects all available rows from this table. Pagination was not required for this particular webpage.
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

### 4. Run the project

Run the scripts in this order:

```bash
python inspect_site.py
python scraper.py
python clean_data.py
python analyze_data.py
```

- `inspect_site.py`: Examines the weather website structure.
- `scraper.py`: Collects weather data using Selenium and saves it to `weather_data_raw.csv`.
- `clean_data.py`: Cleans the raw data and saves `weather_data_cleaned.csv`.
- `analyze_data.py`: Analyzes the cleaned data and displays visualizations.

**Note:** Google Chrome is required for Selenium browser automation.