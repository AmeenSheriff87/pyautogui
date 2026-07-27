import pyautogui
import time
import pyperclip
from datetime import datetime

# -------------------------------
# Step 1: Open Chrome
# -------------------------------

print("Opening  Microsoft Edge...")
pyautogui.hotkey("win", "r")
time.sleep(2)

pyautogui.write("msedge")
pyautogui.press("enter")

time.sleep(5)


# -------------------------------
# Step 2: Open Al Jazeera Oman
# -------------------------------

print("Opening website...")

pyautogui.hotkey("ctrl", "l")

pyautogui.write(
    "https://www.aljazeera.com/where/oman/",
    interval=0.02
)

pyautogui.press("enter")

time.sleep(8)


# -------------------------------
# Step 3: Copy top headline
# -------------------------------

print("Copying headline...")

# Go to beginning of webpage
pyautogui.hotkey("ctrl", "home")

time.sleep(3)

# Select headline text using keyboard
# (adjust TAB count if website layout changes)

pyautogui.press("tab", presses=10, interval=0.3)

pyautogui.hotkey("shift", "down")

pyautogui.hotkey("ctrl", "c")

time.sleep(2)


headline = pyperclip.paste()

if headline.strip() == "":
    headline = "Unable to fetch headline"

print("Headline:")
print(headline)


# -------------------------------
# Step 4: Open Excel
# -------------------------------

print("Opening Excel...")

pyautogui.hotkey("win", "r")

time.sleep(2)

pyautogui.write("excel")

pyautogui.press("enter")

time.sleep(8)


# -------------------------------
# Step 5: Enter data
# -------------------------------

current_time = datetime.now().strftime(
    "%Y-%m-%d %H:%M:%S"
)

comment = "TODAY FLASH HEADLINES"


# Excel row:
# Date | Headline | Comment

pyautogui.write(current_time)

pyautogui.press("tab")

pyautogui.write(headline)

pyautogui.press("tab")

pyautogui.write(comment)


# -------------------------------
# Step 6: Save Excel file
# -------------------------------

today = datetime.now().strftime("%Y-%m-%d")

filename = f"daily_report_{today}.xlsx"


pyautogui.hotkey("ctrl", "shift", "s")

time.sleep(3)


pyautogui.write(filename)

pyautogui.press("enter")

time.sleep(5)


# -------------------------------
# Step 7: Screenshot
# -------------------------------

print("Taking screenshot...")

pyautogui.press("printscreen")

time.sleep(2)

# Open Paint

pyautogui.hotkey("win", "r")

time.sleep(2)

pyautogui.write("mspaint")

pyautogui.press("enter")

time.sleep(5)


pyautogui.hotkey("ctrl", "v")

time.sleep(3)


screenshot_name = f"daily_report_screenshot_{today}.png"


pyautogui.hotkey("ctrl", "s")

time.sleep(3)

pyautogui.write(screenshot_name)

pyautogui.press("enter")

print("Completed Successfully!")