from selenium import webdriver
from selenium.webdriver.common.by import By
import time 
driver = webdriver.Chrome()
driver.get("https://demoqa.com/automation-practice-form")
hobbies = driver.find_element(By.ID , "hobbies-checkbox-1")
print("Initial State: ",hobbies.is_selected())
hobbies.click()
print("After Clicking State: ",hobbies.is_selected())
hobbies.click()
print("Second Time Clicking State: ",hobbies.is_selected())
time.sleep(5)
driver.quit()