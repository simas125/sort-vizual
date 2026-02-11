import matplotlib.pyplot as plt
import random

arr = [random.randint(1, 100) for _ in range(30)]
fig, ax = plt.subplots(figsize=(10, 6))
# draw bars once and keep the returned Rects for updates
bars = ax.bar(range(len(arr)), arr)
# set y limit a bit above the max value
ax.set_ylim(0, max(arr) * 1.1)
ax.set_title("Random Bar Chart")
fig.tight_layout()
plt.show()
