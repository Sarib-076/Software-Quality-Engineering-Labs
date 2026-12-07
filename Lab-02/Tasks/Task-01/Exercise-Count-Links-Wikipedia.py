from selenium import webdriver
from selenium.webdriver.common.by import By

driver = webdriver.Chrome()

driver.get("https://www.wikipedia.org/")

all_anchors = driver.find_elements(By.TAG_NAME, 'a')


print(f"Total anchor tags on {driver.title} is: ", len(all_anchors))

driver.quit()