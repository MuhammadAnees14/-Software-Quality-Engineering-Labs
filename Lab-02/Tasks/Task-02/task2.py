from selenium import webdriver
from selenium.webdriver.common.by import By
driver = webdriver.Chrome()
driver.get("https://en.wikipedia.org/w/index.php?title=Special:UserLogin")
username_by_id = driver.find_element(By.ID, "wpName1")
print("1. Found username field using ID locator.")
username_by_name = driver.find_element(By.NAME, "wpName")
print("2. Found username field using NAME locator.")
username_by_css = driver.find_element(By.CSS_SELECTOR, "input#wpName1")
print("3. Found username field using CSS SELECTOR locator.")
driver.quit()