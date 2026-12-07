from selenium import webdriver
import time

driver = webdriver.Chrome()

driver.get("https://www.youtube.com")


title_1 = driver.title

driver.refresh()

title_2 = driver.title



print("Title before refreshing: ", title_1)

print("Title after refreshing: ", title_2)