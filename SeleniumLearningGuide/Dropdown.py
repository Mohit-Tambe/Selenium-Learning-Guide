from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support.ui import Select
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.common.action_chains import ActionChains
from selenium.webdriver.support import expected_conditions as EC
import time
options=webdriver.ChromeOptions()
options.add_argument("--incognito")
options.add_argument("--start-maximized")
driver=webdriver.Chrome(options=options)
wait=WebDriverWait(driver,25)
try:
    driver.get("https://the-internet.herokuapp.com/dropdown")
    dropdown=wait.until(EC.presence_of_element_located((By.CSS_SELECTOR,"select#dropdown")))
    #using XPATH :- By.XPATH,"//select[@id='dropdown']"
    x=Select(dropdown)
    x.select_by_index(2)
    time.sleep(2)
    x.select_by_value("1")
    time.sleep(2)
    x.select_by_visible_text("Option 2")
    time.sleep(2)
finally:
    driver.quit()