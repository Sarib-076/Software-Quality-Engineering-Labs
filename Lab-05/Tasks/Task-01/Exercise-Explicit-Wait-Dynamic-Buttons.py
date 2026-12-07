import time
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

driver = webdriver.Chrome()
driver.maximize_window()

driver.get("https://demoqa.com/dynamic-properties")
start = time.time()


wait = WebDriverWait(driver, 10)


enable_btn = wait.until(EC.element_to_be_clickable((By.ID, "enableAfter")))
print(f"[{time.time() - start:.1f}s] 'Will enable 5 seconds' is clickable -> enabled = {enable_btn.is_enabled()}")
enable_btn.click()
print("        clicked it")


color_btn = wait.until(
    lambda d: "text-danger" in d.find_element(By.ID, "colorChange").get_attribute("class")
    and d.find_element(By.ID, "colorChange")
)
print(f"[{time.time() - start:.1f}s] 'Color Change' button changed colour -> class = {color_btn.get_attribute('class')}")
color_btn.click()
print("        clicked it")


visible_btn = wait.until(EC.visibility_of_element_located((By.ID, "visibleAfter")))
print(f"[{time.time() - start:.1f}s] 'Visible After 5 Seconds' is visible -> displayed = {visible_btn.is_displayed()}")
visible_btn.click()
print("        clicked it")

print("All three dynamic buttons were waited for and clicked.")

driver.quit()
