from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import Select
import time
import subprocess

# Laravel project path
project_dir = r"C:\Users\praba\Documents\Laravel\LeavePage"

# Start Laravel server in background
server_process = subprocess.Popen(["php", "artisan", "serve"], cwd=project_dir)

# Optional: wait a bit to let server start
time.sleep(10)




service = Service(executable_path="chromedriver.exe")
driver = webdriver.Chrome(service=service)

driver.get("http://127.0.0.1:8000/")

input_element = driver.find_element(By.CLASS_NAME, "form-control")
input_element.clear()
input_element.send_keys("500500")

input_password = driver.find_element(By.NAME, "password")
input_password.clear()
input_password.send_keys("1234" + Keys.ENTER)

WebDriverWait(driver, 10).until(
    EC.presence_of_element_located((By.ID, "new-application-button"))
    )

click_new_application = driver.find_element(By.ID, "new-application-button")
click_new_application.click()


#Click leave type and select workshop
WebDriverWait(driver, 10).until(
    EC.presence_of_element_located((By.ID, "select-leave-types"))
    )
click_select_leave_types = driver.find_element(By.ID, "select-leave-types")
#click_select_leave_types.click()
select = Select(click_select_leave_types)
select.select_by_visible_text("Workshop")



time.sleep(10)

driver.quit()
server_process.terminate()
