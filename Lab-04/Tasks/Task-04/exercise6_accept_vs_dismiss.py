# Exercise 6 - Compare Accept and Dismiss (confirmation dialog run twice)
from selenium import webdriver
from selenium.webdriver.common.by import By
import time

driver = webdriver.Chrome()
driver.maximize_window()
driver.get("https://demoqa.com/alerts")
time.sleep(2)

# Run 1: Accept (OK)
btn = driver.find_element(By.ID, "confirmButton")
driver.execute_script("arguments[0].scrollIntoView(true);", btn)
btn.click()
time.sleep(1)
driver.switch_to.alert.accept()
time.sleep(1)
accept_result = driver.find_element(By.ID, "confirmResult").text
print("After ACCEPT  ->", accept_result)

# Run 2: Dismiss (Cancel)
btn = driver.find_element(By.ID, "confirmButton")
btn.click()
time.sleep(1)
driver.switch_to.alert.dismiss()
time.sleep(1)
dismiss_result = driver.find_element(By.ID, "confirmResult").text
print("After DISMISS ->", dismiss_result)

print("\n--- Comparison ---")
print("Accept  :", accept_result)
print("Dismiss :", dismiss_result)
print("Different responses:", accept_result != dismiss_result)

driver.quit()
