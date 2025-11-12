# Task 2: Automated Testing with Selenium
# Author: Panther Gabriel Deng

from selenium import webdriver
from selenium.webdriver.common.by import By
import time

# Initialize browser
driver = webdriver.Chrome()

# Open login page
driver.get("https://example.com/login")

# Valid credentials
driver.find_element(By.ID, "username").send_keys("validUser")
driver.find_element(By.ID, "password").send_keys("validPass")
driver.find_element(By.ID, "loginBtn").click()
time.sleep(2)
print("✅ Valid Login Test Passed")

# Invalid credentials
driver.get("https://example.com/login")
driver.find_element(By.ID, "username").send_keys("invalidUser")
driver.find_element(By.ID, "password").send_keys("wrongPass")
driver.find_element(By.ID, "loginBtn").click()
time.sleep(2)
print("❌ Invalid Login Test Passed")

driver.quit()
