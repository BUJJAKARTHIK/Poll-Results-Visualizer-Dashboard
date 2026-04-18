import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

# -------------------------------
# STEP 1: Create Synthetic Data
# -------------------------------
np.random.seed(42)

n = 500

data = pd.DataFrame({
    "Respondent_ID": range(1, n+1),
    "Region": np.random.choice(["North", "South", "East", "West"], n),
    "Age_Group": np.random.choice(["18-25", "26-35", "36-50"], n),
    "Product": np.random.choice(["Product A", "Product B", "Product C"], n),
    "Date": pd.date_range(start="2024-01-01", periods=n, freq='D')
})

# Save dataset
data.to_csv("data/poll_data.csv", index=False)

print("Dataset Created!")

# -------------------------------
# STEP 2: Load Data
# -------------------------------
df = pd.read_csv("data/poll_data.csv")

# -------------------------------
# STEP 3: Cleaning
# -------------------------------
df.dropna(inplace=True)

# -------------------------------
# STEP 4: Analysis
# -------------------------------

# Count votes
vote_counts = df["Product"].value_counts()

# Percentage
vote_percent = df["Product"].value_counts(normalize=True) * 100

print("\nVote Counts:\n", vote_counts)
print("\nVote Percentage:\n", vote_percent)

# -------------------------------
# STEP 5: Visualization
# -------------------------------

# Bar Chart
plt.figure()
sns.countplot(x="Product", data=df)
plt.title("Product Preference")
plt.savefig("outputs/bar_chart.png")
plt.show()

# Pie Chart
plt.figure()
vote_counts.plot.pie(autopct='%1.1f%%')
plt.title("Vote Share")
plt.ylabel("")
plt.savefig("outputs/pie_chart.png")
plt.show()

# Region-wise
plt.figure()
sns.countplot(x="Region", hue="Product", data=df)
plt.title("Region-wise Preference")
plt.savefig("outputs/region_chart.png")
plt.show()

# -------------------------------
# STEP 6: Insights
# -------------------------------

top_product = vote_counts.idxmax()
print(f"\nMost Preferred Product: {top_product}")