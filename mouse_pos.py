import pyautogui
import time

# Coordinates to move to (change as needed)
x1 = 1180
y1 = 1052

x2 = 1169
y2 = 418

# Optional delay before action starts
time.sleep(2)

# Move to (x, y) over 0.5 seconds and click
pyautogui.moveTo(x1, y1, duration=0.5)
pyautogui.rightClick()

print(f"Mouse clicked at ({x1}, {y1})")

time.sleep(1)

pyautogui.moveTo(x2, y2, duration=0.5)
pyautogui.click()

print(f"Mouse clicked at ({x2}, {y2})")


