import matplotlib.pyplot as plt

tools = ['Python', 'OpenCV', 'MediaPipe', 'Streamlit', 'PIL', 'NumPy', 'VS Code', 'Git']
usage = [100, 90, 85, 80, 70, 65, 100, 100]

plt.figure(figsize=(10,6))
plt.barh(tools, usage, color='skyblue')
plt.xlabel('Usage Level (%)')
plt.title('Development Environment & Library Usage')
plt.gca().invert_yaxis()  # Highest usage on top
plt.show()

