from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support.ui import Select
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.action_chains import ActionChains
import time
options=webdriver.ChromeOptions()
options.add_argument("--incognito")
#options.add_argument("--start-maximized")
driver=webdriver.Chrome(options=options)
wait=WebDriverWait(driver,20)
actions=ActionChains(driver)
try:
    driver.get("https://chess.com")
    print(driver.current_window_handle)
    driver.switch_to.new_window("tab")
    driver.get("https://wikipedia.com")
    driver.get("https://masayahome.com")
    driver.back()
    time.sleep(2)
    driver.forward()
    print(driver.window_handles)
    time.sleep(2)
    driver.switch_to.window(driver.window_handles[0])
    driver.close()
    driver.switch_to.window(driver.window_handles[0])
    driver.get("https://amazon.com")
    print(driver.window_handles)
    #the difference between close() and quit()
finally:
    driver.quit()
