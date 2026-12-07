import os
OUT_DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "Output", "screenshots")
os.makedirs(OUT_DIR, exist_ok=True)
from selenium import webdriver

driver = webdriver.Chrome()
driver.set_window_size(1366, 768)

websites = {
    "wikipedia": "https://www.wikipedia.org/",
    "python": "https://www.python.org/",
    "selenium": "https://www.selenium.dev/",
}

for name, url in websites.items():
    driver.get(url)
    file_path = os.path.join(OUT_DIR, f"task-01-{name}.png")
    driver.save_screenshot(file_path)
    print(f"Saved screenshot of {driver.title!r} -> {os.path.basename(file_path)}")

driver.quit()
