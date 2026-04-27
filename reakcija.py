import tkinter as tk
import time
import random

start_time = 0
best_time = None

def start_game():
    status.config(text="Gaidi zaļo krāsu...")
    button.config(bg="red")
    root.after(random.randint(2000, 5000), go)

def go():
    global start_time
    button.config(bg="green")
    status.config(text="SPIED TAGAD!")
    start_time = time.time()

def click():
    global start_time, best_time

    if button["bg"] == "green":
        reakcija = time.time() - start_time
        status.config(text=f"Tavs laiks: {reakcija:.3f} s")
        button.config(bg="gray")

        # Best score
        if best_time is None or reakcija < best_time:
            best_time = reakcija
            best_label.config(text=f"Best: {best_time:.3f} s")
            saglabat()

    else:
        status.config(text="Par agru!")

def saglabat():
    with open("best_score.txt", "w") as f:
        f.write(str(best_time))

def ieladet():
    global best_time
    try:
        with open("best_score.txt", "r") as f:
            best_time = float(f.read())
            best_label.config(text=f"Best: {best_time:.3f} s")
    except:
        pass

# GUI
root = tk.Tk()
root.title("Reaction Test")
root.geometry("300x300")

status = tk.Label(root, text="Nospied START", font=("Arial", 12))
status.pack(pady=20)

button = tk.Button(root, text="CLICK", width=15, height=3, command=click, bg="gray")
button.pack(pady=20)

tk.Button(root, text="Sākt", command=start_game).pack()

best_label = tk.Label(root, text="Best: -")
best_label.pack(pady=10)

ieladet()

root.mainloop()