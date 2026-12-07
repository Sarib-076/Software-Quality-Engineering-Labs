from selenium import webdriver
from selenium.webdriver.common.by import By

driver = webdriver.Chrome()
driver.maximize_window()

driver.get("https://demoqa.com/automation-practice-form")


radios = driver.find_elements(By.CSS_SELECTOR, "input[name='gender']")
print("Gender options found:", len(radios))


def print_states():
    for radio in radios:
        print(f"  {radio.get_attribute('value'):<7} selected = {radio.is_selected()}")


def select(radio_id):
    label = driver.find_element(By.CSS_SELECTOR, f"label[for='{radio_id}']")
    driver.execute_script("arguments[0].scrollIntoView({block: 'center'});", label)
    label.click()


select("gender-radio-1")
print("After selecting Male:")
print_states()

select("gender-radio-2")
print("After selecting Female:")
print_states()

selected_count = sum(1 for radio in radios if radio.is_selected())
print("Options selected in the group:", selected_count)
assert selected_count == 1, "More than one option is selected"

driver.quit()
