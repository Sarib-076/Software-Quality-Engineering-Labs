from selenium import webdriver
from selenium.webdriver.common.by import By

driver = webdriver.Chrome()

driver.get("https://the-internet.herokuapp.com/login")

uName_1 = driver.find_element(By.CSS_SELECTOR, '#username')
print(f"Found by CSS_SELECTOR: <{uName_1.tag_name}> id={uName_1.get_attribute('id')}")

uName_2 = driver.find_element(By.NAME, 'username')
print(f"Found by NAME: <{uName_2.tag_name}> id={uName_2.get_attribute('id')}")

uName_3 = driver.find_element(By.ID, 'username')
print(f"Found by ID: <{uName_3.tag_name}> id={uName_3.get_attribute('id')}")



driver.quit()
