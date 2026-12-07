import time
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


URL = "https://the-internet.herokuapp.com/dynamic_loading/2"
START_BUTTON = (By.CSS_SELECTOR, "#start button")
TARGET = (By.ID, "finish")



def implicit_wait_test():
    driver = webdriver.Chrome()
    driver.implicitly_wait(10)  
    driver.get(URL)
    driver.find_element(*START_BUTTON).click()
    start = time.time()
    element = driver.find_element(*TARGET)
    elapsed = time.time() - start
    print(f"Implicit wait: found '{element.text}' in {elapsed:.2f}s")
    driver.quit()
    return elapsed


def explicit_wait_test():
    driver = webdriver.Chrome()
    driver.get(URL)
    driver.find_element(*START_BUTTON).click()
    start = time.time()
    element = WebDriverWait(driver, 10).until(EC.visibility_of_element_located(TARGET))
    elapsed = time.time() - start
    print(f"Explicit wait: found '{element.text}' in {elapsed:.2f}s")
    driver.quit()
    return elapsed


implicit_time = implicit_wait_test()
explicit_time = explicit_wait_test()

print()
print(f"Timeout set for both: 10s")
print(f"Implicit wait took  : {implicit_time:.2f}s")
print(f"Explicit wait took  : {explicit_time:.2f}s")
print(f"Difference          : {abs(implicit_time - explicit_time):.2f}s")
