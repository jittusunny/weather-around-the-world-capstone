import pandas as pd
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import NoSuchElementException

def get_weather_value(row, class_name):
    elements = row.find_elements(By.CLASS_NAME, class_name)

    if elements:
        return elements[0].text.strip()

    return None

# Configure Chrome browser
options = webdriver.ChromeOptions()

# Set a custom user-agent
options.add_argument(
    "user-agent=Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 Chrome/131.0.0.0 Safari/537.36"
)

# Open the Chrome browser
driver = webdriver.Chrome(options=options)

try:
    # Open the weather website
    driver.get("https://www.timeanddate.com/weather/")

    # Wait until the weather table appears
    WebDriverWait(driver, 20).until(
        EC.presence_of_element_located((By.TAG_NAME, "table"))
    )

    print("Website opened successfully!")
    # Find the weather table
    table = driver.find_element(By.TAG_NAME, "table")

    # Find all rows in the table
    rows = table.find_elements(By.TAG_NAME, "tr")

    print("Total rows found:", len(rows))

    # Create an empty list to store weather information
    weather_data = []

    # Extract information from all city rows
    for row in rows[1:]:

        city = get_weather_value(
            row, "tad-weather-table__city-cell"
        )

        country = get_weather_value(
            row, "tad-weather-table__country-cell"
        )

        # Skip rows that do not contain a city or country
        if not city or not country:
            continue

        # Extract weather condition
        condition_element = row.find_elements(
            By.CLASS_NAME, "tad-weather-table__conditions-text"
        )

        if condition_element:
            condition = condition_element[0].get_attribute(
                "textContent"
            ).strip()
        else:
            condition = None

        temperature = get_weather_value(
            row, "tad-weather-table__temperature-cell"
        )

        wind = get_weather_value(
            row, "tad-weather-table__wind-cell"
        )

        local_time = get_weather_value(
            row, "tad-weather-table__time-cell"
        )

        weather_data.append({
            "City": city,
            "Country": country,
            "Condition": condition,
            "Temperature": temperature,
            "Wind": wind,
            "Local_Time": local_time
        })

    print("\nTotal weather records collected:", len(weather_data))

    print("\nFirst five weather records:")
    for record in weather_data[:5]:
        print(record)
# Convert the scraped data into a Pandas DataFrame
    df = pd.DataFrame(weather_data)

    # Save the raw data to a CSV file
    df.to_csv("weather_data_raw.csv", index=False)

    print("\nRaw weather data saved successfully!")
    print("Total records saved:", len(df))

finally:
    # Close the browser
    driver.quit()
