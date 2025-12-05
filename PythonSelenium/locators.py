from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions
from selenium.webdriver.support.wait import WebDriverWait

service_obj = Service("C:\\Pyhton\\chromedriver\\chromedriver.exe")
driver = webdriver.Chrome(service=service_obj)
driver.get("https://rahulshettyacademy.com/angularpractice/")
driver.title
driver.implicitly_wait(2)
driver.find_element(By.CSS_SELECTOR,"input[name='name']").send_keys("Preethy")
driver.find_element(By.NAME,"email").send_keys("j.preethykumar@gmail.com")
driver.find_element(By.ID,"exampleInputPassword1").send_keys("abc123")
driver.find_element(By.ID,"exampleCheck1").click()
driver.find_element(By.XPATH,"//input[@type = 'submit']").click()
wait = WebDriverWait(driver,10)
wait.until(expected_conditions.presence_of_element_located((By.XPATH,"//div[contains(@class,'alert-success')]")))
message = driver.find_element(By.XPATH,"//div[contains(@class,'alert-success')]").text
print(message)
assert "Sucess" in message



