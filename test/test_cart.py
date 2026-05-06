from selenium import webdriver
from selenium.webdriver.common.by import By
import pytest

def test_cart(login_in_driver):
    driver = login_in_driver

    #Agregar producto al carrito
    driver.find_elements(By.CLASS_NAME, "btn_inventory")[0].click()

    contador_cart = driver.find_element(By.CLASS_NAME, "shopping_cart_badge")

    assert contador_cart.text == "1"