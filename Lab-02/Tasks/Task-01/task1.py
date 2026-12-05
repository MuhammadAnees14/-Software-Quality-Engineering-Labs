from selenium import webdriver
from selenium.webdriver.common.by import By
driver = webdriver.Chrome()
driver.get("https://en.wikipedia.org/wiki/Main_Page")
found = driver.find_elements(By.TAG_NAME, 'a')
print("Total links found: ", len(found))
driver.quit()