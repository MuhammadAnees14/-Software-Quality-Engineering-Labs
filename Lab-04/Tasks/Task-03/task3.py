from selenium import webdriver
from selenium.webdriver.common.by import By
driver = webdriver.Chrome()
driver.get("https://demoqa.com/alerts")
prompt_button = driver.find_element(By.ID, "promtButton")
prompt_button.click()
promptAlert = driver.switch_to.alert
promptAlert.send_keys("Muhammad Anees")
promptAlert.accept()
promptResult = driver.find_element(By.ID, "promptResult")
print("Prompt Alert Resul Text:", promptResult.text)
driver.quit()