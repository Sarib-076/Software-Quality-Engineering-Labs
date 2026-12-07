# Exercise 3 - Handle All Alert Types (DemoQA)
from selenium import webdriver
from selenium.webdriver.common.by import By
import time

driver = webdriver.Chrome()
driver.maximize_window()
driver.get("https://demoqa.com/alerts")
time.sleep(2)

# 1. Simple alert
btn = driver.find_element(By.ID, "alertButton")
driver.execute_script("arguments[0].scrollIntoView(true);", btn)
btn.click()
time.sleep(1)
alert = driver.switch_to.alert
print("Simple alert message:", alert.text)
alert.accept()
time.sleep(1)

# 2. Confirmation dialog
btn = driver.find_element(By.ID, "confirmButton")
driver.execute_script("arguments[0].scrollIntoView(true);", btn)
btn.click()
time.sleep(1)
alert = driver.switch_to.alert
print("Confirm dialog message:", alert.text)
alert.accept()
time.sleep(1)

# 3. Prompt dialog
btn = driver.find_element(By.ID, "promtButton")
driver.execute_script("arguments[0].scrollIntoView(true);", btn)
btn.click()
time.sleep(1)
alert = driver.switch_to.alert
print("Prompt dialog message:", alert.text)
alert.send_keys("Sarib")
alert.accept()
time.sleep(1)

driver.quit()
