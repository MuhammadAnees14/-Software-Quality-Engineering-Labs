from selenium import webdriver
driver = webdriver.Chrome()
driver.get("https://www.pinterest.com/")
before_refresh_title = driver.title
print("Before Refresh: ", before_refresh_title)
driver.refresh()
after_refresh_title = driver.title
print("After Refresh: ", after_refresh_title)
if(before_refresh_title == after_refresh_title):
    print("Title are Same")
else:
    print("Not Same")
driver.quit()