import matplotlib.pyplot as plt
import seaborn as sns
import pandas as pd

# Example performance data for different sunglass styles
data = {
    "Style1": [27, 92, 18],   # [FPS, Accuracy %, Latency ms]
    "Style2": [28, 95, 16],
    "Style3": [26, 90, 20]
}

# Create a DataFrame
df = pd.DataFrame(data, index=["FPS", "Accuracy (%)", "Overlay Latency (ms)"])

# Plot heatmap
plt.figure(figsize=(8,5))
sns.heatmap(df, annot=True, cmap="YlGnBu", fmt=".1f", cbar=True)
plt.title("Performance Evaluation of AI-Based Virtual Sunglass Try-On System")
plt.ylabel("Metrics")
plt.xlabel("Sunglass Style")
plt.tight_layout()
plt.show()
