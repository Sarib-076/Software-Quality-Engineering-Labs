from selenium import webdriver
import time

driver = webdriver.Chrome()
driver.maximize_window()

driver.get("https://www.wikipedia.org/")
print("Title of the Website: ", driver.title)
print(driver.current_url)
time.sleep(2)

driver.back()
print("The Title after navigating back: ", driver.title)
time.sleep(2)

driver.forward()
print("The Title after navigating forward: ", driver.title)
time.sleep(2)

driver.refresh()
print("Title of the Website again after refreshing: ", driver.title)
time.sleep(2)


driver.quit()