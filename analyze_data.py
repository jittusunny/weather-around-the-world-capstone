import pandas as pd


# Load the cleaned weather data
df = pd.read_csv("weather_data_cleaned.csv")

# Display the first five rows
print("First five rows:")
print(df.head())

# Display basic information
print("\nDataset information:")
df.info()

# Find the average temperature
print("\nAverage temperature:")
print(df["Temperature"].mean())

# Find the average wind speed
print("\nAverage wind speed:")
print(df["Wind"].mean())
# Find the hottest city
hottest_city = df.loc[df["Temperature"].idxmax()]
print("\nHottest city:")
print(hottest_city[["City", "Country", "Temperature"]])

# Find the coldest city
coldest_city = df.loc[df["Temperature"].idxmin()]
print("\nColdest city:")
print(coldest_city[["City", "Country", "Temperature"]])
# Find the top 5 hottest cities
top_5_hottest = df.nlargest(5, "Temperature")

print("\nTop 5 hottest cities:")
print(top_5_hottest[["City", "Country", "Temperature"]])

# Find the top 5 coldest cities
top_5_coldest = df.nsmallest(5, "Temperature")

print("\nTop 5 coldest cities:")
print(top_5_coldest[["City", "Country", "Temperature"]])
# Count the number of cities for each weather condition
condition_counts = df["Condition"].value_counts()

print("\nWeather condition summary:")
print(condition_counts)
# Temperature summary
print("\nTemperature summary:")
print(df["Temperature"].describe())

import matplotlib.pyplot as plt

# Get the top 10 hottest cities
top_10_hottest = df.nlargest(10, "Temperature")

# Create a bar chart
plt.figure(figsize=(10, 6))
plt.bar(top_10_hottest["City"], top_10_hottest["Temperature"])

plt.title("Top 10 Hottest Cities")
plt.xlabel("City")
plt.ylabel("Temperature (°F)")
plt.xticks(rotation=45)
plt.tight_layout()

plt.show()

 # Create a line plot of temperatures across cities
plt.figure(figsize=(12, 6))

plt.plot(df["City"], df["Temperature"], marker="o")

plt.title("Temperature Across Cities")
plt.xlabel("City")
plt.ylabel("Temperature (°F)")
plt.xticks(rotation=90)
plt.grid(True)

plt.tight_layout()
plt.show()

# Create a histogram of temperatures
plt.figure(figsize=(10, 6))

plt.hist(df["Temperature"], bins=10, edgecolor="black")

plt.title("Temperature Distribution Across Cities")
plt.xlabel("Temperature (°F)")
plt.ylabel("Number of Cities")

plt.tight_layout()
plt.show()