import matplotlib.pyplot as plt
import random

arr = [random.randint(1, 100) for _ in range(30)]

fig, ax = plt.subplots(figsize=(10, 6))

def update_plot(arr):
    ax.clear()
    bars = ax.bar(range(len(arr)), arr)
    ax.set_ylim(0, max(arr) * 1.1)
    ax.set_title("Sorting")
    fig.canvas.draw_idle()

    fig.canvas.draw()
def bubble_sort(arr):
    for i in range(len(arr)):
        for j in range(len(arr) - 1):
            if arr[j] > arr[j + 1]:
                arr[j], arr[j + 1] = arr[j + 1], arr[j]
        update_plot(arr)

bubble_sort(arr)
# show the plot
plt.show()

# close the plot when the window is closed
fig.canvas.mpl_connect('close_event', lambda event: plt.close(event.guiEvent.get()))
