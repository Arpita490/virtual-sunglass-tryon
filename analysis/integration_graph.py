import matplotlib.pyplot as plt
import numpy as np

# Module combinations
modules = [
    "Camera → UI",
    "Camera → Facial Detection → Overlay → UI",
    "Full System (All Modules)"
]

# Performance metrics
fps = [30, 28, 27]              # Frames per second
accuracy = [0, 92, 90]          # Accuracy %, 0 for stage without scoring
latency = [10, 15, 20]          # Overlay latency in milliseconds

# Set positions for grouped bars
x = np.arange(len(modules))
width = 0.25

# Create grouped bar chart
plt.figure(figsize=(12,6))
plt.bar(x - width, fps, width, label='FPS', color='skyblue')
plt.bar(x, accuracy, width, label='Accuracy (%)', color='lightgreen')
plt.bar(x + width, latency, width, label='Overlay Latency (ms)', color='salmon')

# Labels and Title
plt.xlabel('Module Combination')
plt.ylabel('Metrics')
plt.title('System Integration Performance Metrics')
plt.xticks(x, modules, rotation=20)
plt.legend()
plt.grid(axis='y', linestyle='--', alpha=0.7)
plt.tight_layout()

# Show plot
plt.show()
