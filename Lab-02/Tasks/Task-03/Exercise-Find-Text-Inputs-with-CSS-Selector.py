from selenium import webdriver
from selenium.webdriver.common.by import By

driver = webdriver.Chrome()

driver.get("https://www.selenium.dev/selenium/web/web-form.html")


txt_elements = driver.find_elements(By.CSS_SELECTOR, 'input[type="text"]')
print(f"Number of text inputs on '{driver.title}': {len(txt_elements)}")


for i, element in enumerate(txt_elements, start=1):
    print(f"{i}. name = {element.get_attribute('name')}")

driver.quit()
