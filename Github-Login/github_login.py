from selenium import webdriver
from selenium.webdriver.common.by import By
import time
driver = webdriver.Chrome()
driver.implicitly_wait(10)

# 1. GitHub homepage
driver.get("https://github.com/")
driver.maximize_window()

# 2. Sign in
driver.find_element(By.PARTIAL_LINK_TEXT, "Sign in").click()

# 3. Email
driver.find_element(By.ID, "login_field").send_keys("smhasnain43@gmail.com")

# 4. Password
driver.find_element(By.ID, "password").send_keys("")

# 5. Sign In
driver.find_element(By.XPATH,"/html/body/div[1]/div[4]/main/div/div[2]/form/div[3]/input").click()

# 6. 2FA
driver.find_element(By.ID, "app_totp").send_keys("")
time.sleep(3)

# 7. Go to your GitHub profile
driver.get("https://github.com/smhasnain678")

time.sleep(5)
driver.quit()

