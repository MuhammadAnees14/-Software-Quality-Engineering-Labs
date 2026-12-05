# Task 1
import time
from selenium import webdriver
urls = [
    ("https://www.wikipedia.org", "wikipedia_site.png"),
    ("https://www.python.org", "python_site.png"),
    ("https://demoqa.com", "demoqa_site.png"),
]
driver = webdriver.Chrome()
try:
    driver.maximize_window()
    for url, filename in urls:
        driver.get(url)
        time.sleep(2)
        driver.save_screenshot(filename)
        print(f"Saved screenshot for {url} -> {filename}")
finally:
    driver.quit()