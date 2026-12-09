from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.action_chains import ActionChains
from selenium.webdriver.support.ui import Select
import time
options=webdriver.ChromeOptions()
options.add_argument("--incognito")
options.add_argument("--start-maximized")
driver=webdriver.Chrome(options=options)
actions=ActionChains(driver)
wait=WebDriverWait(driver,20)
try:
    driver.get("https://books.toscrape.com")
    wait.until(EC.element_to_be_clickable((By.XPATH,"//img[@alt='A Light in the Attic']"))).click()
    p=wait.until(EC.presence_of_element_located((By.XPATH,"//article[@class='product_page']")))
    img=p.find_element(By.XPATH,".//div[@id='product_gallery']//img").get_attribute("src")#here the xpath means ".//" dot means find inside the current element at any depth , then find div element with id product gallery inside the p,article element ,and then inside that div element find img tab , and get attribute refers to take src attribute from the img tag.
    title=p.find_element(By.XPATH,".//div[@class='col-sm-6 product_main']//h1").text
    price=p.find_element(By.XPATH,".//p[@class='price_color']").get_attribute("textContent")
    availability=p.find_element(By.XPATH,".//p[@class='instock availability']").text.strip()
    dict={
        "image source":img,
        "book title":title,
        "price":price,
        "availability":availability,

    }
    print(dict)
#   With the dot    ".//p"  -> searches only inside the parent
#   Without the dot "//p"   -> searches the WHOLE page, even with parent.find_element
finally:
    driver.quit()