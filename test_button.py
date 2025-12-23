from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

driver = webdriver.Chrome()

driver.get("https://the-internet.herokuapp.com/add_remove_elements/")

assert "The Internet" in driver.title

add_button = driver.find_element(By.XPATH, "//button[text()='Add Element']")
add_button.click()

wait = WebDriverWait(driver, 10)
delete_button = wait.until(
    EC.visibility_of_element_located((By.CLASS_NAME, "added-manually"))
)

assert delete_button.is_displayed()

input("To close browser press enter")

driver.quit()
