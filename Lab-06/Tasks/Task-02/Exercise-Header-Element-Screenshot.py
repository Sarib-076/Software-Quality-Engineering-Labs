import os
OUT_DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "Output", "screenshots")
os.makedirs(OUT_DIR, exist_ok=True)
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

driver = webdriver.Chrome()
driver.set_window_size(1366, 768)

driver.get("https://www.selenium.dev/")

# The site's header bar is the <nav> inside <header> (the <header> tag itself is 0 px high)
# Wait until it is visible, then screenshot only that element
header = WebDriverWait(driver, 10).until(EC.visibility_of_element_located((By.CSS_SELECTOR, "header nav")))
file_path = os.path.join(OUT_DIR, "task-02-header.png")
header.screenshot(file_path)
print(f"Header size: {header.size['width']}x{header.size['height']} px")
print(f"Saved header screenshot -> {os.path.basename(file_path)}")

driver.quit()
