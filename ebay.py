import selenium, requests, re, time
import logging
from selenium import webdriver
from selenium.webdriver.firefox.service import Service
from selenium.webdriver.firefox.options import Options
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
# from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys

# log_path='NUL'
def open_chrome():
    service = Service(executable_path='./geckodriver.exe')
    options = Options()
    options.binary_location = 'C:\\Program Files\\Mozilla Firefox\\firefox.exe'
    # options.add_experimental_option('detach', True)
    # options.add_argument('--disable-gpu-compositing')
    # options.add_argument('--enable-software-compositing')
    # options.add_argument('--disable-gpu')
    # options.add_argument('--disable-software-rasterizer')
    # options.add_argument('--disable-dev-shm-usage')
    # options.add_argument('--no-sandbox')
    # options.add_argument('--disable-background-timer-throttling')
    # options.add_argument('--disable-backgrounding-occluded-windows')
    # options.add_argument('--disable-renderer-backgrounding')
    # options.add_argument('--remote-debugging-port=9222')
    # options.add_argument('--ignore-certificate-errors')
    # options.add_argument('--ignore-ssl-errors')
    # options.add_argument('--disable-web-security')  # Use with caution
    # options.add_argument('--allow-running-insecure-content')
    return options, service
    
def scrap_data(option, service):
    driver = webdriver.Firefox(options=option, service=service)
    wait = WebDriverWait(driver, 10)
    list_of_page_title = []
    list_of_crunt_url = []
    list_of_prod_links = []
    list_of_prod_title = []
    list_of_prod_descip = []
    list_of_prod_price = []
    try:
            
        driver.get('https://www.ebay.com/')
        driver.maximize_window()
        search_elemt = driver.find_element(By.ID, 'gh-ac')
        search_elemt.send_keys('smart phones', Keys.ENTER)
        time.sleep(5)
        for y in range(1, 2):
            try:

                # paginton_body = driver.find_element(By.CSS_SELECTOR, 'body')
                # page2_elemt = driver.find_element(By.CSS_SELECTOR, f'#srp-river-results > ul > li.srp-river-answer.srp-river-answer--BASIC_PAGINATION_V2 > div.s-pagination > div.s-pagination__container > nav > ol > li:nth-child({y}) > a')
                page2_elemt = wait.until(EC.presence_of_element_located((By.CSS_SELECTOR, f'#srp-river-results > ul > li.srp-river-answer.srp-river-answer--BASIC_PAGINATION_V2 > div.s-pagination > div.s-pagination__container > nav > ol > li:nth-child({y}) > a')))
                page2_elemt.send_keys(Keys.ENTER)
                time.sleep(5)
                # driver.implicitly_wait(5)
                # paginton_body = driver.find_element(By.CSS_SELECTOR, 'body')
                paginton_body = wait.until(EC.presence_of_element_located((By.TAG_NAME, 'body')))
                for b in range(1,37):
                    paginton_body.send_keys(Keys.PAGE_DOWN) 
                    # time.sleep(1)
                paginton_body.send_keys(Keys.PAGE_UP)
                driver.implicitly_wait(2)   
                time.sleep(5)
                # s-card__price
                try:
                    product_links = wait.until(EC.presence_of_all_elements_located((By.CLASS_NAME, 'su-link')))
                    product_container = wait.until(EC.presence_of_all_elements_located((By.CLASS_NAME, 'su-card-container__content')))
                    print(product_container)
                    for i in range(len(product_container)):
                        product_price = product_container[i].find_elements(By.CLASS_NAME, 's-card__price')
                        print(product_price[0].text)
                        list_of_prod_price.append(product_price[0].text)
                    print(len(product_links))
                    print(product_price)
                    list_of_prod_links.append(product_links[0].get_attribute('href'))
                    print(product_links[0].text)
                    print(product_price[0].text)
                    list_of_prod_title.append(product_links[0].text)
                    list_of_prod_price.append(product_price[0].text)
                    list_of_page_title.append(driver.title)
                    list_of_crunt_url.append(driver.current_url)
                    
                except:
                    print('something is wrong')
                
                

            except Exception as e:
                print(f'could not navigate to page {y} because of {e}')
        # time.sleep(10)
        print(list_of_page_title)
        print(list_of_crunt_url)
        print(list_of_prod_links)
        print(list_of_prod_title)
        print(list_of_prod_price)
    finally:
        driver.quit()

option, service = open_chrome()
scrap_data(option, service)

#srp-river-results > ul > li.srp-river-answer.srp-river-answer--BASIC_PAGINATION_V2 > div.s-pagination > div.s-pagination__container > nav > ol > li:nth-child(2) > a
#srp-river-results > ul > li.srp-river-answer.srp-river-answer--BASIC_PAGINATION_V2 > div.s-pagination > div.s-pagination__container > nav > ol > li:nth-child(3) > a
