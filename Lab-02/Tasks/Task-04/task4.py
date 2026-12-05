from selenium import webdriver
from selenium.webdriver.common.by import By
driver = webdriver.Chrome()
driver.get("https://www.w3schools.com/html/html_tables.asp")
xpath_expression = "//table[@id='customers']//tr[3]/td[2]"
cell_element = driver.find_element(By.XPATH, xpath_expression)
print(f"Text inside the 2nd <td> of the 3rd <tr>: {cell_element.text}")
driver.quit()