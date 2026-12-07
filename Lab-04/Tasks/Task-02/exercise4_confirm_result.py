# Exercise 4 - Verify Confirmation Result (dismiss -> read result text)
from selenium import webdriver
from selenium.webdriver.common.by import By
import time

driver = webdriver.Chrome()
driver.maximize_window()
driver.get("https://demoqa.com/alerts")
time.sleep(2)

btn = driver.find_element(By.ID, "confirmButton")
driver.execute_script("arguments[0].scrollIntoView(true);", btn)
btn.click()
time.sleep(1)

alert = driver.switch_to.alert
print("Alert message:", alert.text)
alert.dismiss()          # Cancel
time.sleep(1)

result = driver.find_element(By.ID, "confirmResult").text
print("Result text:", result)

if "Cancel" in result:
    print("PASS: Result shows Cancel was selected")
else:
    print("FAIL: Unexpected result")

driver.quit()
