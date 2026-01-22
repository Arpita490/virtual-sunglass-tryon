import matplotlib.pyplot as plt
import numpy as np

# Systems for comparison
systems = ['Proposed System', 'Baseline 1', 'Baseline 2']

# Performance metrics for each system: [FPS, Accuracy %, Latency ms]
fps = [27, 22, 20]
accuracy = [92, 85, 80]
latency = [18, 25, 30]

# X-axis positions
x = np.arange(len(systems))
width = 0.25

# Plot grouped bar chart
plt.figure(figsize=(10,6))
plt.bar(x - width, fps, width, label='FPS', color='skyblue')
plt.bar(x, accuracy, width, label='Accuracy (%)', color='lightgreen')
plt.bar(x + width, latency, width, label='Overlay Latency (ms)', color='salmon')

# Labels and title
plt.xlabel('Systems')
plt.ylabel('Metrics')
plt.title('Comparison of Proposed System with Existing Baseline Systems')
plt.xticks(x, systems)
plt.legend()
plt.grid(axis='y', linestyle='--', alpha=0.7)
plt.tight_layout()

# Show plot
plt.show()
