# Unemployment Analysis with Python

import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Load dataset
data = pd.read_csv("Unemployment.csv")

# Clean column names (remove spaces)
data.columns = data.columns.str.strip()

# Rename for simplicity
data.rename(columns={
    "Region": "State",
    "Date": "Date",
    "Frequency": "Frequency",
    "Estimated Unemployment Rate (%)": "Unemployment Rate",
    "Estimated Employed": "Employed",
    "Estimated Labour Participation Rate (%)": "Labour Participation Rate",
    "Area": "Area"
}, inplace=True)

# Convert Date column to datetime
data["Date"] = pd.to_datetime(data["Date"], dayfirst=True)

# Basic Info
print("Dataset Shape:", data.shape)
print("\nColumns:", data.columns)
print("\nFirst 5 rows:\n", data.head())

# Unemployment Distribution
plt.figure(figsize=(8,5))
sns.histplot(data["Unemployment Rate"], bins=30, kde=True, color="orange")
plt.title("Unemployment Rate Distribution")
plt.show()

# State-wise Average Unemployment
plt.figure(figsize=(12,6))
state_avg = data.groupby("State")["Unemployment Rate"].mean().sort_values(ascending=False)
sns.barplot(x=state_avg.index, y=state_avg.values,hue=state_avg.index, palette="viridis")
plt.xticks(rotation=90)
plt.title("Average State-wise Unemployment Rate")
plt.ylabel("Unemployment Rate (%)")
plt.show()

# Area-wise Unemployment (Urban vs Rural)
plt.figure(figsize=(6,5))
sns.boxplot(x="Area", y="Unemployment Rate",hue = "Area", data=data, palette="Set2")
plt.title("Unemployment Rate by Area")
plt.show()

# Monthly Trend
monthly = data.groupby(data["Date"].dt.to_period("M")).mean(numeric_only=True)

plt.figure(figsize=(10,5))
monthly["Unemployment Rate"].plot(marker="o", color="red")
plt.title("Monthly Unemployment Trend")
plt.ylabel("Unemployment Rate (%)")
plt.show()

# Correlation Heatmap
plt.figure(figsize=(8,5))
sns.heatmap(data.corr(numeric_only=True), annot=True, cmap="coolwarm")
plt.title("Correlation Heatmap")
plt.show()

#  Insights
print("\n Insights:")
print("- Highest unemployment rate recorded:", data['Unemployment Rate'].max())
print("- Lowest unemployment rate recorded:", data['Unemployment Rate'].min())
print("- Average unemployment rate:", data['Unemployment Rate'].mean())
