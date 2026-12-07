from selenium import webdriver
from selenium.webdriver.common.by import By

driver = webdriver.Chrome()
driver.maximize_window()

driver.get("https://demoqa.com/automation-practice-form")


checkbox = driver.find_element(By.ID, "hobbies-checkbox-1")
label = driver.find_element(By.CSS_SELECTOR, "label[for='hobbies-checkbox-1']")
driver.execute_script("arguments[0].scrollIntoView({block: 'center'});", label)


initial_state = checkbox.is_selected()
print("Initial state      :", initial_state)

label.click()
after_first_click = checkbox.is_selected()
print("After first click  :", after_first_click)
assert after_first_click != initial_state, "State did not change after the first click"

label.click()
after_second_click = checkbox.is_selected()
print("After second click :", after_second_click)
assert after_second_click == initial_state, "State did not return to the original"

print("Checkbox toggled and returned to its original state.")

driver.quit()
