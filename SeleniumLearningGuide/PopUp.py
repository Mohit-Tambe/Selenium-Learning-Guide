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
wait=WebDriverWait(driver,20)
try:
    driver.get("https://masayahome.com")
    try:
        wait.until(EC.element_to_be_clickable((By.CLASS_NAME,"ecomsend__Modal__CloseText"))).click()
    except Exception as e:
        print("Pop up not arrived ",e)
    frogs=wait.until(EC.presence_of_all_elements_located((By.CLASS_NAME,"huk_menu_item_text")))
    for frog in frogs:
        name=frog.get_attribute("textContent").strip()
        if "bedtime" in name.lower():
            x=frog.find_element(By.XPATH,"./ancestor::a").get_attribute("href")#"From this element (frog), go up through its parents and find the <a> link that contains it. Then get that link's href."
            driver.get(x)
            break
    time.sleep(5)
finally:
    driver.quit()