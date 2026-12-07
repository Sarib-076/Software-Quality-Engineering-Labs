from selenium import webdriver
import time

driver = webdriver.Chrome()

driver.get("https://www.wikipedia.org/")
print("Title of Website 1: ", driver.title)
print(driver.current_url)
time.sleep(3)

driver.get("https://www.youtube.com")
print("Title of Website 2: ", driver.title)
print(driver.current_url)
time.sleep(3)

driver.get("https://openai.com/")
print("Title of Website 3: ", driver.title)
print(driver.current_url)
time.sleep(3)

driver.back()
driver.back()

print("The Title after 2 times navigating back: ", driver.title)

driver.forward()

print("The Title after 1 time navigating forward: ", driver.title)

driver.quit()