from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import Select

driver = webdriver.Chrome()

driver.get("https://www.selenium.dev/selenium/web/web-form.html")

dropdown = Select(driver.find_element(By.NAME, "my-select"))
print("Options:", [option.text for option in dropdown.options])

dropdown.select_by_visible_text("Two")
print("By visible text 'Two' ->", dropdown.first_selected_option.text)

dropdown.select_by_index(3)
print("By index 3        ->", dropdown.first_selected_option.text)

dropdown.select_by_value("1")
print("By value '1'      ->", dropdown.first_selected_option.text)

driver.quit()
