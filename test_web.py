from selenium import webdriver
from selenium.webdriver.common.by import By
import time

driver = webdriver.Chrome()

driver.get("https://www.google.com")

assert "Google" in driver.title

search_box = driver.find_element(By.NAME, "q")
search_box.send_keys("Software Testing")
search_box.submit()

time.sleep(30)

driver.quit()