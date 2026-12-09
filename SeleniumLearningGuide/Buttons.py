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
try:
    driver.get("https://google.com")
    wait.until(EC.element_to_be_clickable((By.XPATH,"//span[@class='lTxWLe']"))).click()
    search=wait.until(EC.presence_of_element_located((By.XPATH,"//textarea[@jsname='yZiJbe']")))
    search.click()
    search.send_keys("Yuva home Tutors")
    search.send_keys(Keys.ENTER)
    time.sleep(5)
    driver.back()
    wait.until(EC.element_to_be_clickable((By.LINK_TEXT,"मराठी"))).click()
    print(driver.title)
    driver.get("https://chess.com")
    wait.until(EC.element_to_be_clickable((By.XPATH,"//span[text()='Play']"))).click()
    wait.until(EC.element_to_be_clickable((By.CSS_SELECTOR,"a[href='/play/online']"))).click()#find <a> tag and then inside it find the attribute href="/play/online"
    wait.until(EC.element_to_be_clickable((By.CSS_SELECTOR,"span.cc-dropdown-button-label"))).click()
    #find a span tag whose class is "cc-dropdown-button-label"
    wait.until(EC.element_to_be_clickable((By.XPATH,"//span[text()='3 + 2']"))).click()
    wait.until(EC.element_to_be_clickable((By.CSS_SELECTOR,"button.cc-button-component_b359d5b"))).click()
    wait.until(EC.element_to_be_clickable((By.CSS_SELECTOR,"a#guest-button"))).click()#find an <a> tag that has the id checkboxes
    driver.get("https://wikipedia.com")
    wait.until(EC.element_to_be_clickable((By.CSS_SELECTOR,"a[href='//de.wikipedia.org/']"))).click()
    print(driver.title)
    driver.back()
    input2=wait.until(EC.element_to_be_clickable((By.CSS_SELECTOR,"input#searchInput")))
    input2.click()
    input2.send_keys("Jenkins")
    input2.send_keys(Keys.ENTER)


    time.sleep(5)

finally:
    driver.quit()