import pyautogui
import time
from pathlib import Path

image_folder = Path("images")
image_folder.mkdir(exist_ok=True)

print("Switch to your Streamlit dashboard within 5 seconds...")
time.sleep(5)

screenshot = pyautogui.screenshot()

screenshot_path = image_folder / "dashboard_overview.png"
screenshot.save(screenshot_path)

print("Screenshot saved successfully!")
print(screenshot_path.resolve())