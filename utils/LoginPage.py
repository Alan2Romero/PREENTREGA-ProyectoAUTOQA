from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys

def login(driver):
    driver.get("https://www.saucedemo.com")
    # SECCION INTERACCION CON NAVEGADOR #
    # LOGIN USUARIO
    usuario = driver.find_element(By.ID,"user-name")
    usuario.send_keys("standard_user")

    # LOGIN CONTRASEÑA
    contraseña = driver.find_element(By.ID, "password")
    contraseña.send_keys("secret_sauce")

    # LOGIN PRESS
    contraseña.send_keys(Keys.RETURN)
