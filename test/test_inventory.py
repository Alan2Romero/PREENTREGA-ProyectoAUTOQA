from selenium import webdriver
from selenium.webdriver.common.by import By
import pytest

from page.login_page import LoginPage
from page.inventory_page import InventoryPage

@pytest.mark.SMOKE
def test_inventory_title(driver_logged):
    inventory_page = InventoryPage(driver_logged)

    titulo = driver_logged.title
    assert titulo == "Swag Labs", "El titulo de la pagina a la que se accede no es correcto"

@pytest.mark.SMOKE
def test_productos_visibles(driver_logged):
    inventory_page = InventoryPage(driver_logged)

    productos = driver_logged.find_elements(By.CLASS_NAME,"inventory-item")
    assert len(productos) > 0

@pytest.mark.SMOKE
def test_ui_elements(driver_logged):
    inventory_page = InventoryPage(driver_logged)

    menu = driver_logged.menu_button(By.CLASS_NAME,"menu_button_container")
    filtro_visible = driver_logged.filtro_visible(By.CLASS_NAME,"select_container")

    assert menu.is_displayed(), "El icono del menu no esta presente en la pagina"
    assert filtro_visible(), "El filtro del catalogo no esta presente en la pagina"