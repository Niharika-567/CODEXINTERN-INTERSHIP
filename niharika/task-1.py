import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns   # Only for heatmap styling

# ------------------- LOAD CSV -------------------
df = pd.read_csv("sample_data.csv")   # Replace your CSV file path

print("First 5 Rows:\n", df.head())
print("\nBasic Info:")
print(df.info())
print("\nStatistical Summary:\n", df.describe())

# ------------------- BASIC ANALYSIS -------------------
# Example: Calculate average of a selected column
selected_column = 'Sales'  # Change based on your data
average_value = df[selected_column].mean()
print(f"\nAverage of '{selected_column}' column: {average_value:.2f}")

# ------------------- BAR CHART -------------------
plt.figure(figsize=(7,4))
df.groupby('Category')['Sales'].sum().plot(kind='bar')
plt.title("Total Sales by Category")
plt.ylabel("Sales")
plt.xlabel("Category")
plt.show()

# ------------------- SCATTER PLOT -------------------
plt.figure(figsize=(6,4))
plt.scatter(df['Sales'], df['Profit'])
plt.title("Sales vs Profit")
plt.xlabel("Sales")
plt.ylabel("Profit")
plt.show()

# ------------------- HEATMAP -------------------
# ------------------- HEATMAP -------------------
plt.figure(figsize=(6,4))
numeric_df = df.select_dtypes(include=['int64','float64'])
sns.heatmap(numeric_df.corr(), annot=True, cmap="coolwarm", fmt=".2f")
plt.title("Correlation Heatmap")
plt.show()

