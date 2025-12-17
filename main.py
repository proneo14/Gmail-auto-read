import pyautogui
import time

# -----------------------------
# CONFIGURATION
# -----------------------------

# List of click positions: (x, y)
click_positions = [
    (354, 189),   # Click 1 position
    (559, 186),   # Click 2 position
    (1762, 190)    # Click 3 position
]

# Time delay (seconds) AFTER each click
click_delays = [
    1,  # Delay after click 1
    1,  # Delay after click 2
    1   # Delay after click 3
]

# Initial delay before starting (gives you time to switch windows)
start_delay = 5

# -----------------------------
# SCRIPT
# -----------------------------

print(f"Starting in {start_delay} seconds...")
time.sleep(start_delay)

for i in range(5):

    for i, (x, y) in enumerate(click_positions):
        pyautogui.click(x, y)
        print(f"Clicked at ({x}, {y})")

        if i < len(click_delays):
            time.sleep(click_delays[i])

print("Done clicking.")
