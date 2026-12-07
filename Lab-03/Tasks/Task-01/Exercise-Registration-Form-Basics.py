from selenium import webdriver
from selenium.webdriver.common.by import By

driver = webdriver.Chrome()
driver.maximize_window()

driver.get("https://demoqa.com/automation-practice-form")

first_name = driver.find_element(By.ID, "firstName")
last_name = driver.find_element(By.ID, "lastName")
email = driver.find_element(By.CSS_SELECTOR, "#userEmail")
mobile = driver.find_element(By.XPATH, "//input[@id='userNumber']")

first_name.send_keys("Sarib")
last_name.send_keys("Farooqui")
email.send_keys("abc.def@example.com")


male_label = driver.find_element(By.CSS_SELECTOR, "label[for='gender-radio-1']")
driver.execute_script("arguments[0].scrollIntoView({block: 'center'});", male_label)
male_label.click()

mobile.send_keys("0300123456")


print("First name :", first_name.get_attribute("value"))
print("Last name  :", last_name.get_attribute("value"))
print("Email      :", email.get_attribute("value"))
print("Gender Male selected:", driver.find_element(By.ID, "gender-radio-1").is_selected())
print("Mobile     :", mobile.get_attribute("value"))

assert first_name.get_attribute("value") == "Sarib"
assert last_name.get_attribute("value") == "Farooqui"
assert email.get_attribute("value") == "abc.def@example.com"
assert driver.find_element(By.ID, "gender-radio-1").is_selected()
assert mobile.get_attribute("value") == "0300123456"
print("All entered values verified.")

driver.quit()