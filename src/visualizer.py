import matplotlib.pyplot as plt
import random
from matplotlib.animation import FuncAnimation

arr = [random.randint(1, 1000) for _ in range(50)]
fig, ax = plt.subplots(figsize=(15, 9))
bars = ax.bar(range(len(arr)), arr)
ax.set_ylim(0, max(arr) * 1.1)
ax.set_title("Sorting")
fig.tight_layout()
# bubble sort animation
def update(frame):
    global arr
    n = len(arr)
    if frame < n:
        for j in range(0, n - frame - 1):
             if arr[j] > arr[j + 1]:
                arr[j], arr[j + 1] = arr[j + 1], arr[j]
    for bar, value in zip(bars, arr):
        bar.set_height(value)
    return bars
ani = FuncAnimation(fig, update, frames=len(arr), interval=2000, repeat=False)
plt.show()
