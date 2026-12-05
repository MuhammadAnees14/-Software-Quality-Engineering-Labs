from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
driver = webdriver.Chrome()
try:
    driver.get("https://demoqa.com/dynamic-properties")
    wait = WebDriverWait(driver, 10)
    btn1 = wait.until(
        EC.element_to_be_clickable((By.ID, "enableAfter"))
    )
    btn1.click()
    print("Enable After 5 Seconds button clicked")
    btn2 = wait.until(
        EC.presence_of_element_located((By.ID, "colorChange"))
    )
    wait.until(
        EC.element_to_be_clickable((By.ID, "colorChange"))
    )
    print("Color Change button is clickable")
    btn3 = wait.until(
        EC.visibility_of_element_located((By.ID, "visibleAfter"))
    )
    btn3.click()
    print("Visible After 5 Seconds button clicked")
finally:
    driver.quit()