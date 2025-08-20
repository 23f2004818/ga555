import seaborn as sns
import matplotlib.pyplot as plt
import pandas as pd
import numpy as np

# Set style for professional look
sns.set_style("whitegrid")
sns.set_context("talk")

# Generate synthetic seasonal revenue data
np.random.seed(42)
months = pd.date_range(start="2023-01-01", periods=12, freq="M")
revenue = 50000 + 15000 * np.sin(np.linspace(0, 2 * np.pi, 12)) + np.random.normal(0, 3000, 12)

# Put data into a DataFrame
df = pd.DataFrame({
    "Month": months,
    "Revenue": revenue
})

# Create figure with correct size for 512x512
plt.figure(figsize=(8, 8))  # 8 inches * 64 dpi = 512 px

# Lineplot
sns.lineplot(
    data=df,
    x="Month",
    y="Revenue",
    marker="o",
    linewidth=2.5,
    color="royalblue"
)

# Titles and labels
plt.title("Monthly Business Revenue Trends (Synthetic Data)", fontsize=16, weight="bold")
plt.xlabel("Month")
plt.ylabel("Revenue (USD)")
plt.xticks(rotation=45)

# Save as PNG with required dimensions
plt.savefig("chart.png", dpi=64, bbox_inches="tight")
plt.close()
