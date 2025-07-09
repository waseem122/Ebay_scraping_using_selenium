import selenium, requests, re, time
from selenium.webdriver import Chrome
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys


def open_chrome():
    service = Service(executable_path='./chromedriver.exe')
    options = Options()
    options.add_experimental_option('detach', True)
    return service, options
    
def scrap_data(service, options):
    driver = Chrome(service=service, options=options)
    driver.get('https://www.ebay.com/')
    driver.maximize_window()
    search_elemt = driver.find_element(By.ID, 'gh-ac')
    search_elemt.send_keys('smart phones', Keys.ENTER)
    page_body = driver.find_element(By.CSS_SELECTOR, 'body')
    print(page_body)
    for i in range(1,37):
        page_body.send_keys(Keys.PAGE_DOWN)
    page_body.send_keys(Keys.PAGE_UP)
    print(driver.title)
    print(driver.current_url)
    time.sleep(10)
    driver.close()

service,options = open_chrome()
scrap_data(service,options)
