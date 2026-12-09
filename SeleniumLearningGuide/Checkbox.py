from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support.ui import Select
from selenium.webdriver.common.action_chains import ActionChains
from selenium.webdriver.support import expected_conditions as EC
import time
options=webdriver.ChromeOptions()
options.add_argument("--incognito")
options.add_argument("--start-maximized")
driver=webdriver.Chrome(options=options)
wait=WebDriverWait(driver,20)
try:
    driver.get("https://the-internet.herokuapp.com/checkboxes")
    checkbox=wait.until(EC.presence_of_all_elements_located((By.CSS_SELECTOR,"#checkboxes input")))#find an element with id=chekboxes then search deep inside that element and locate all <input> elements
    first=checkbox[0]
    second=checkbox[1]
    print(second.is_selected())
    second.click()
    print(second.is_selected())
    first.click()
    print(first.is_selected())
    time.sleep(2)
finally:
    driver.quit()