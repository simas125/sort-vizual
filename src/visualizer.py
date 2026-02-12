import matplotlib.pyplot as plt
import random
from matplotlib.animation import FuncAnimation
from matplotlib.widgets import RadioButtons

arr = [random.randint(1, 1000) for _ in range(50)]
fig, ax = plt.subplots(figsize=(15, 9))
bars = ax.bar(range(len(arr)), arr)
states = []
ax.set_ylim(0, max(arr) * 1.1)
ax.set_title("Sorting")
fig.tight_layout()
rax = plt.axes([0.05, 0.7, 0.15, 0.15])
radio = RadioButtons(rax, ('bubble', 'selection', 'insertion'))
ALGO = None
ani = None
def choose_algorithm(label):
    global ALGO
    global states
    global ani
    if ani is not None:
        try:
            ani.event_source.stop()
        except Exception:
            pass
    if label == "bubble":
        states = bubble_sort_states(arr)
        ani = FuncAnimation(fig, update, frames=len(states), interval=50, repeat=False)
    elif label == "selection":
        states = selection_sort_states(arr)
        ani = FuncAnimation(fig, update, frames=len(states), interval=50, repeat=False)
    elif label == "insertion":
        states = insertion_sort_states(arr)
        ani = FuncAnimation(fig, update, frames=len(states), interval=50, repeat=False)
    fig.canvas.draw_idle()
    ALGO = label
radio.on_clicked(choose_algorithm)
def bubble_sort_states(a):
    a = a.copy()
    states = []
    n = len(a)
    for i in range(n):
        for j in range(0, n - i - 1):
            if a[j] > a[j + 1]:
                a[j], a[j + 1] = a[j +1], a[j]
                states.append(a.copy())
    return states
def selection_sort_states(a):
    a = a.copy()
    states = []
    n = len(a)

    for i in range(n):
        min_idx = i
        for j in range(i + 1, n):
            if a[j] < a[min_idx]:
                min_idx = j
                states.append(a.copy())

        if min_idx != i:
            a[i], a[min_idx] = a[min_idx], a[i]
            states.append(a.copy())
    return states
def insertion_sort_states(a):
    a = a.copy()
    states = []
    n = len(a)
    for i in range(1, n):
        key = a[i]
        j = i - 1
        while j >= 0 and a[j] > key:
            a[j + 1] = a[j]
            j -= 1
            states.append(a.copy())
        a[j + 1] = key
        states.append(a.copy())
    return states

def update(frame):
    global states
    current = states[frame]
    for bar, value in zip(bars, current):
        bar.set_height(value)
    return bars
states = bubble_sort_states(arr)
plt.show()
