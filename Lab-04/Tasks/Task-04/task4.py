from selenium import webdriver
from selenium.webdriver.common.by import By
driver = webdriver.Chrome()
driver.get("https://demoqa.com/alerts")
confirm_button = driver.find_element(By.ID, "confirmButton")
confirm_button.click()
confirmAlert = driver.switch_to.alert
confirmAlert.dismiss()
confirmResult = driver.find_element(By.ID, "confirmResult")
print("Confirmation Alert Dismiss Result:", confirmResult.text)
confirm_button.click()
confirmAlert = driver.switch_to.alert
confirmAlert.accept()
confirmResult = driver.find_element(By.ID, "confirmResult")
print("Confirmation Alert Accept Result:", confirmResult.text)
driver.quit()