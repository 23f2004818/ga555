import seaborn as sns
import matplotlib.pyplot as plt
import pandas as pd
import numpy as np

# Generate simple synthetic data
np.random.seed(42)
months = pd.date_range(start="2023-01", periods=12, freq="M")
revenue = 20000 + 5000 * np.sin(np.linspace(0, 2*np.pi, 12))

df = pd.DataFrame({"Month": months, "Revenue": revenue})

# Seaborn style
sns.set_style("whitegrid")
sns.set_context("notebook")

# Create lineplot ✅
plt.figure(figsize=(8, 8))
sns.lineplot(data=df, x="Month", y="Revenue", marker="o", color="royalblue")

# Titles/labels
plt.title("Monthly Revenue Trends", fontsize=16, fontweight="bold")
plt.xlabel("Month")
plt.ylabel("Revenue ($)")
plt.xticks(rotation=45)

# Save exactly 512x512
plt.savefig("chart.png", dpi=64, bbox_inches="tight")
plt.close()
