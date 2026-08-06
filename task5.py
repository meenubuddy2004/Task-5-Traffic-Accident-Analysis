import pandas as pd
import matplotlib.pyplot as plt

# Read the accident dataset
df = pd.read_csv("US_Accidents_March23.csv", encoding="latin1")

# Display first 5 rows
print(df.head())

# Display column names
print(df.columns)

# Check missing values
print(df.isnull().sum())

# Accident count by weather condition
weather = df["Weather_Condition"].value_counts().head(10)

plt.figure(figsize=(10, 6))
weather.plot(kind="bar")

plt.title("Top 10 Weather Conditions During Accidents")
plt.xlabel("Weather Condition")
plt.ylabel("Number of Accidents")
plt.xticks(rotation=45)
plt.tight_layout()

plt.savefig("task5_weather.png")
plt.show()