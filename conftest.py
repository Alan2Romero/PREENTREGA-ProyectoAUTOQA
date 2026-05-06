import pytest 
from selenium import webdriver
from utils.LoginPage import login

# Variable Global 
@pytest.fixture
def driver():
    # Opciones de Chrome
    options = webdriver.ChromeOptions()
    # Apertura de Chrome en Incognito
    options.add_argument("--incongnito")

    driver = webdriver.Chrome(options= options)

    yield driver
    
    driver.quit()

@pytest.fixture
def login_in_driver(driver):
    login(driver)
    return driver