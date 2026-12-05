from selenium import webdriver
from selenium.webdriver.common.by import By
import time 
driver = webdriver.Chrome()
driver.get("https://demoqa.com/automation-practice-form")
male = driver.find_element(By.ID , "gender-radio-1")
female = driver.find_element(By.ID , "gender-radio-2")
male.click()
print("After Clicking Male: ")
print("Is Male Selected",male.is_selected())
print("Is Female Selected",female.is_selected())
female.click()
print("After Clicking Female:")
print("Is Male Selected",male.is_selected())
print("Is Female Selected",female.is_selected())
time.sleep(5)
driver.quit()