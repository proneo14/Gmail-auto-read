import pyautogui
import time
import threading
import tkinter as tk
from tkinter import messagebox

pyautogui.FAILSAFE = True  # move mouse to top-left to abort

# ---------------- Core Logic ----------------

def capture_position(x_entry, y_entry):
    messagebox.showinfo(
        "Capture Mouse Position",
        "Move your mouse to the desired location.\n"
        "Position will be captured in 3 seconds."
    )
    time.sleep(3)
    x, y = pyautogui.position()
    x_entry.delete(0, tk.END)
    y_entry.delete(0, tk.END)
    x_entry.insert(0, str(x))
    y_entry.insert(0, str(y))

def start_clicking():
    try:
        positions = [
            (int(x1.get()), int(y1.get())),
            (int(x2.get()), int(y2.get())),
            (int(x3.get()), int(y3.get()))
        ]

        delays = [
            float(d1.get()),
            float(d2.get()),
            float(d3.get())
        ]

        final_delay = float(d_final.get())
        loops = int(loop_count.get())
        start_delay = float(start_delay_entry.get())

    except ValueError:
        messagebox.showerror("Input Error", "Please enter valid numbers.")
        return

    def run():
        time.sleep(start_delay)

        for _ in range(loops):
            for i, (x, y) in enumerate(positions):
                pyautogui.click(x, y)
                time.sleep(delays[i])

            # delay after last click
            time.sleep(final_delay)

        messagebox.showinfo("Done", "Autoclicking finished.")

    threading.Thread(target=run, daemon=True).start()

# ---------------- GUI ----------------

root = tk.Tk()
root.title("3-Point Autoclicker")

tk.Label(root, text="Click Positions (x, y) | Delay after click (s)").grid(
    row=0, column=0, columnspan=6, pady=5
)

def click_row(row, label):
    tk.Label(root, text=label).grid(row=row, column=0)

    x = tk.Entry(root, width=6)
    x.grid(row=row, column=1)

    y = tk.Entry(root, width=6)
    y.grid(row=row, column=2)

    d = tk.Entry(root, width=6)
    d.insert(0, "1")
    d.grid(row=row, column=3)

    btn = tk.Button(
        root,
        text="Get Pos",
        command=lambda: capture_position(x, y)
    )
    btn.grid(row=row, column=4, padx=5)

    return x, y, d

x1, y1, d1 = click_row(1, "Click 1")
x2, y2, d2 = click_row(2, "Click 2")
x3, y3, d3 = click_row(3, "Click 3")

tk.Label(root, text="Delay after last click (s)").grid(row=4, column=0, columnspan=2)
d_final = tk.Entry(root, width=6)
d_final.insert(0, "2")
d_final.grid(row=4, column=2)

tk.Label(root, text="Loop count").grid(row=5, column=0)
loop_count = tk.Entry(root, width=6)
loop_count.insert(0, "5")
loop_count.grid(row=5, column=1)

tk.Label(root, text="Start delay (s)").grid(row=6, column=0)
start_delay_entry = tk.Entry(root, width=6)
start_delay_entry.insert(0, "5")
start_delay_entry.grid(row=6, column=1)

tk.Button(
    root,
    text="Start",
    command=start_clicking,
    bg="green",
    fg="white",
    width=20
).grid(row=7, column=0, columnspan=6, pady=10)

root.mainloop()
