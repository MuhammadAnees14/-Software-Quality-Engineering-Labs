from selenium import webdriver
from selenium.webdriver.common.by import By
driver = webdriver.Chrome()
driver.get("https://demoqa.com/alerts")
alert_button = driver.find_element(By.ID, "alertButton")
alert_button.click()
alert = driver.switch_to.alert
print("Alert text:", alert.text)
alert.accept()
confirm_button = driver.find_element(By.ID, "confirmButton")
confirm_button.click()
confirmAlert = driver.switch_to.alert
print("Confirmation Alert text:", confirmAlert.text)
alert.accept()
prompt_button = driver.find_element(By.ID, "promtButton")
prompt_button.click()
promptAlert = driver.switch_to.alert
print("Prompt Alert text:", promptAlert.text)
driver.quit()