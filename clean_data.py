
import pandas as pd

# Load the raw weather data
df = pd.read_csv("weather_data_raw.csv")

# Display the first five rows
print("First five rows:")
print(df.head())

# Display the last five rows
print("\nLast five rows:")
print(df.tail())

# Display DataFrame information
print("\nDataFrame information:")
df.info()

# Display summary statistics
print("\nSummary statistics:")
print(df.describe(include="all"))
# Check the number of missing values in each column
print("\nMissing values in each column:")
print(df.isnull().sum())

# Display rows that contain missing values
print("\nRows containing missing values:")
missing_rows = df[df.isnull().any(axis=1)]
print(missing_rows.to_string(index=False))

# Check and remove duplicate rows
print("\nNumber of duplicate rows before cleaning:")
print(df.duplicated().sum())

df = df.drop_duplicates()

print("Number of duplicate rows after cleaning:")
print(df.duplicated().sum())

# Remove rows with missing weather information
df_clean = df.dropna(subset=["Condition", "Temperature", "Wind"]).copy()

# Reset the index after removing rows
df_clean = df_clean.reset_index(drop=True)

# Check the cleaned dataset
print("\nCleaned dataset:")
print(df_clean.head())

print("\nMissing values after cleaning:")
print(df_clean.isnull().sum())

print("\nNumber of records after cleaning:", len(df_clean))
# Convert Temperature from text to numeric values
df_clean["Temperature"] = pd.to_numeric(
    df_clean["Temperature"].str.replace(" °F", "", regex=False),
    errors="coerce"
)

# Convert Wind from text to numeric values
df_clean["Wind"] = pd.to_numeric(
    df_clean["Wind"].str.replace(" mph", "", regex=False),
    errors="coerce"
)
# Remove rows with missing values created during numeric conversion
df_clean = df_clean.dropna()

print("\nMissing values after final cleaning:")
print(df_clean.isnull().sum())

print("\nFinal number of records:")
print(len(df_clean))
# Display the converted columns
print("\nTemperature and Wind after conversion:")
print(df_clean[["City", "Temperature", "Wind"]].head())

# Check the data types
print("\nData types after conversion:")
print(df_clean.dtypes)
print("\nMissing values after numeric conversion:")
print(df_clean.isnull().sum())

print("\nFinal number of records:")
print(len(df_clean))
# Save the cleaned dataset to a CSV file
df_clean.to_csv("weather_data_cleaned.csv", index=False)

print("\nCleaned data saved to weather_data_cleaned.csv")
