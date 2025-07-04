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
    driver.get('https://www.google.com/')

service,options = open_chrome()
scrap_data(service,options)