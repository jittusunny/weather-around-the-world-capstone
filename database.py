
import pandas as pd
import sqlite3

# Load the raw weather data
raw_df = pd.read_csv("weather_data_raw.csv")

# Load the cleaned weather data
cleaned_df = pd.read_csv("weather_data_cleaned.csv")

# Display the raw data
print("Raw weather data:")
print(raw_df.head())

print("\nRaw data shape:", raw_df.shape)

# Display the cleaned data
print("\nCleaned weather data:")
print(cleaned_df.head())

print("\nCleaned data shape:", cleaned_df.shape)

# Check missing values in raw data
print("\nMissing values in raw data:")
print(raw_df.isnull().sum())

# Check duplicate rows in raw data
print("\nDuplicate rows in raw data:")
print(raw_df.duplicated().sum())

# Check missing values in cleaned data
print("\nMissing values in cleaned data:")
print(cleaned_df.isnull().sum())

# Check duplicate rows in cleaned data
print("\nDuplicate rows in cleaned data:")
print(cleaned_df.duplicated().sum())

# Connect to SQLite database
conn = sqlite3.connect("weather.db")

# Save raw data into a SQLite table
raw_df.to_sql("raw_weather", conn, if_exists="replace", index=False)

# Save cleaned data into a SQLite table
cleaned_df.to_sql("cleaned_weather", conn, if_exists="replace", index=False)

print("\nData successfully saved to SQLite database!")

# Check number of records in each table
raw_count = pd.read_sql_query(
    "SELECT COUNT(*) AS total FROM raw_weather", conn
)

cleaned_count = pd.read_sql_query(
    "SELECT COUNT(*) AS total FROM cleaned_weather", conn
)

print("\nRecords in raw_weather table:")
print(raw_count)

print("\nRecords in cleaned_weather table:")
print(cleaned_count)

# Close database connection
conn.close()


