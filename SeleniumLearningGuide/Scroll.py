from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support.ui import Select
from selenium.webdriver.common.action_chains import ActionChains
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import time
options=webdriver.ChromeOptions()
options.add_argument("--incognito")
options.add_argument("--start-maximized")
driver=webdriver.Chrome(options=options)
wait=WebDriverWait(driver,20)
actions=ActionChains(driver)
try:
    driver.get("https://amazon.com")
    s=wait.until(EC.presence_of_element_located((By.XPATH,"//input[@role='searchbox']")))
    s.send_keys("jordans")
    s.send_keys(Keys.ENTER)
    driver.execute_script("window.scrollBy(0,700)")
    time.sleep(2)
    driver.execute_script("window.scrollTo(0,document.body.scrollHeight)")
    print("bottom")
    time.sleep(2)
    driver.execute_script("window.scrollTo(0,0)")
    print("top")
    time.sleep(2)
    element=wait.until(EC.presence_of_element_located((By.XPATH,"//img[@data-image-index='6']")))
    driver.execute_script("arguments[0].scrollIntoView();", element)
    time.sleep(15)

finally:
    driver.quit()
