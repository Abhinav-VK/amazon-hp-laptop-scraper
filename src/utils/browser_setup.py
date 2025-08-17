from selenium import webdriver

def initialize_browser():
    driver = webdriver.Chrome()
    driver.maximize_window()
    return driver

def quit_browser(driver):
    driver.quit()