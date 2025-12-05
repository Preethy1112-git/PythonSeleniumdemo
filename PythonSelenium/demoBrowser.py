import time

from selenium import webdriver
from selenium.webdriver.chrome.service import Service

service_obj = Service("C:\\Python\\chromedriver.exe")
driver = webdriver.Chrome(service=service_obj)
time.sleep(2)
# driver = webdriver.Chrome()
driver.get("https://rahulshettyacademy.com/")

driver.maximize_window()
print(driver.title)
print(driver.current_url)
driver.get("https://rahulshettyacademy.com/seleniumPractise/#/")

#driver.minimize_window()
driver.back()
driver.refresh()
driver.forward()
driver.close()

