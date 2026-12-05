from selenium import webdriver
from selenium.webdriver.common.by import By
driver = webdriver.Chrome()
driver.get("https://github.com/login")
text_inputs = driver.find_elements(By.CSS_SELECTOR, "input[required='required']")
print("Number of text input elements found: ", len(text_inputs))
print("Identifying attributes of the matching elements:")
for index, element in enumerate(text_inputs, start=1):
    elem_id = element.get_attribute("id")
    elem_name = element.get_attribute("name")
    print(f"  - Element {index} -> ID: '{elem_id}' | Name: '{elem_name}'")
driver.quit()