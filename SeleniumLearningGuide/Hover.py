from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.common.action_chains import ActionChains
from selenium.webdriver.support.ui import Select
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
    # XPath and CSS positions start at 1, but Python list indexes start at 0.
    driver.get("https://the-internet.herokuapp.com/hovers")
    image=wait.until(EC.presence_of_element_located((By.XPATH,"(//img[@alt='User Avatar'])[3]")))
    actions.move_to_element(image).perform()
    image2=wait.until(EC.presence_of_element_located((By.XPATH,"(//div[@class='figcaption'])[3]//h5")))
    print(image2.get_attribute("textContent"))
    time.sleep(2)
finally:
    driver.quit()

