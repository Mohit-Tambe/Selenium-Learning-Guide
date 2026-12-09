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
options.add_argument("--start-maximized")
driver=webdriver.Chrome(options=options)
wait=WebDriverWait(driver,20)
actions=ActionChains(driver)
try:
    driver.get("https://books.toscrape.com")
    all_products=[]
    while True:

        products=wait.until(EC.presence_of_all_elements_located((By.XPATH,"//article[@class='product_pod']")))
        for product in products:
            title=product.find_element(By.XPATH,".//img[@class='thumbnail']").get_attribute("alt")
            price=product.find_element(By.XPATH,".//p[@class='price_color']").get_attribute("textContent")
            dict={"title":title,
                "price":price}
            all_products.append(dict)
        try:
            next=wait.until(EC.element_to_be_clickable((By.XPATH,"//a[text()='next']"))),
            old_pro=products[0]#saves the first product of the current page
            next.click()
            wait.until(EC.staleness_of(old_pro))#wait until the first product is completely gone
        except Exception as e:
            print("next did not found")
            break
    print(all_products)
finally:
    driver.quit()