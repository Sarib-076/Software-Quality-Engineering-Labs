# Exercise 5 - Prompt with Name (enter name, accept, verify response)
from selenium import webdriver
from selenium.webdriver.common.by import By
import time

name = "Sarib"

driver = webdriver.Chrome()
driver.maximize_window()
driver.get("https://demoqa.com/alerts")
time.sleep(2)

btn = driver.find_element(By.ID, "promtButton")
driver.execute_script("arguments[0].scrollIntoView(true);", btn)
btn.click()
time.sleep(1)

alert = driver.switch_to.alert
print("Prompt message:", alert.text)
alert.send_keys(name)
alert.accept()
time.sleep(1)

result = driver.find_element(By.ID, "promptResult").text
print("Result text:", result)

if name in result:
    print("PASS: Response contains the entered name")
else:
    print("FAIL: Name not found in response")

driver.quit()
