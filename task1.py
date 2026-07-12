import pandas as pd
import matplotlib.pyplot as plt

# Load CSV file
data = pd.read_excel("C:/Users/user/OneDrive/Desktop/data/data1.xlsx")

# Display data
print(data)

# Calculate average of Marks column
average = data["Marks"].mean()
print("Average Marks:", average)

# Bar Chart
plt.bar(data["Name"], data["Marks"])
plt.title("Marks of Students")
plt.xlabel("Name")
plt.ylabel("Marks")
plt.show()

# Scatter Plot
plt.scatter(data["Age"], data["Marks"])
plt.title("Age vs Marks")
plt.xlabel("Age")
plt.ylabel("Marks")
plt.show()

# Heatmap (Correlation Matrix)
corr = data[["Marks", "Age"]].corr()

plt.imshow(corr, cmap="coolwarm")
plt.colorbar()
plt.xticks([0, 1], ["Marks", "Age"])
plt.yticks([0, 1], ["Marks", "Age"])
plt.title("Heatmap")
plt.show()

# Insights
print("\nInsights:")
print("1. Average Marks =", average)
print("2. Bar chart compares marks of all students.")
print("3. Scatter plot shows the relationship between Age and Marks.")
print("4. Heatmap shows the correlation between Marks and Age.")