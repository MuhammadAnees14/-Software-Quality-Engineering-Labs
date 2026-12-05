# Task 2
import time
from selenium import webdriver
from selenium.webdriver.common.by import By
driver = webdriver.Chrome()
try:
    driver.get("https://demoqa.com")
    driver.maximize_window()
    time.sleep(2)
    header = driver.find_element(By.TAG_NAME, "header")
    header.screenshot("header_screenshot.png")
    print("Saved header screenshot -> header_screenshot.png")
finally:
    driver.quit()