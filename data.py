# Import libraries 
import pandas as pd
import matplotlib.pyplot as plt

# Load dataset 
df = pd.read_csv("data.csv")

# Display first 5 rows
print("First 5 rows of the dataset:")
print(df.head())

# Explore structure
print("\nDataset info:")
print(df.info())

# Check for missing values
print("\nMissing values per column:")
print(df.isnull().sum())

# Clean dataset (if missing values exist, fill or drop)
# Clean dataset (only remove rows missing STATION or ELEVATION)
df = df.dropna(subset=["STATION", "ELEVATION"])

print("\nCleaned dataset shape:", df.shape)

# Grouping: average elevation per station
grouped = df.groupby("STATION")["ELEVATION"].mean()
print("\nMean Elevation per Station:")
print(grouped)

# Identify station with highest average elevation
if not grouped.empty:
    print("\nStation with highest mean elevation:", grouped.idxmax())
else:
    print("\nNo data available after cleaning.")


print("\nCleaned dataset shape:", df.shape)


# Task 3: Visualizations

# Histogram of LATITUDE
df["LATITUDE"].hist(bins=20, edgecolor="black")
plt.title("Distribution of LATITUDE")
plt.xlabel("LATITUDE")
plt.ylabel("Frequency")
plt.show()

# Boxplot of ELEVATION grouped by STATION
df.boxplot(column="ELEVATION", by="STATION", grid=False)
plt.title("Elevation by Station")
plt.suptitle("")   # removes automatic pandas title
plt.xlabel("Station")
plt.ylabel("Elevation")
plt.show()

# Bar chart of average Elevation per Station
grouped.plot(kind="bar", color="skyblue", figsize=(10,5))
plt.title("Average Elevation per Station")
plt.xlabel("Station")
plt.ylabel("Mean Elevation")
plt.show()
