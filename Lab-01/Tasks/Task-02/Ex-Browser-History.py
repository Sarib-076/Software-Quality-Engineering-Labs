from selenium import webdriver
import time

driver = webdriver.Chrome()


driver.get("https://www.wikipedia.org/")
time.sleep(2)

driver.get("https://www.youtube.com")
time.sleep(2)

driver.get("https://openai.com/")
time.sleep(2)



driver.back()
driver.back()

print("Title of the current page: ", driver.title)



driver.forward()

print("Title of the current page: ", driver.title)



driver.quit()