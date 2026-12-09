from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.common.action_chains import ActionChains
from selenium.webdriver.support.ui import Select
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait
import time
options=webdriver.ChromeOptions()
options.add_argument("--incognito")
options.add_argument("--start-maximized")
driver=webdriver.Chrome(options=options)
wait=WebDriverWait(driver,20)
try:
    driver.get("https://the-internet.herokuapp.com/javascript_alerts")
    wait.until(EC.element_to_be_clickable((By.XPATH,"//button[@onclick='jsAlert()']"))).click()
    alert=wait.until(EC.alert_is_present())
    time.sleep(2)
    print(alert.text)
    alert.accept()
    wait.until(EC.element_to_be_clickable((By.XPATH,"//button[@onclick='jsConfirm()']"))).click()
    confirm=wait.until(EC.alert_is_present())
    print(confirm.text)
    time.sleep(2)
    confirm.dismiss()
    wait.until(EC.element_to_be_clickable((By.XPATH,"//button[@onclick='jsPrompt()']"))).click()
    prompt=wait.until(EC.alert_is_present())
    prompt.send_keys("Hello")
    print(prompt.text)
    prompt.accept()
    time.sleep(2)
finally:
    driver.quit()