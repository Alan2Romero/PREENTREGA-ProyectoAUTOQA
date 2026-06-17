from selenium import webdriver
from selenium.webdriver.common.by import By
import pytest

from page.inventory_page import InventoryPage
from page.cart_page import CartPage
from utils.data_reader import read_productos_json

def test_cart_json(driver_logged):
    inventory_page = InventoryPage(driver_logged)
    cart_page = CartPage(driver_logged)

    productos = read_productos_json


    for producto in productos:
        inventory_page.agregar_producto_por_nombre(producto["nombre"])
    
    inventory_page.ir_al_carrito()

    productos_carrito = cart_page.obtener_productos_carrito()

    for productoEsperado in productos:
        encontrado = False
        for productoCarrito in productos_carrito:
            if (productos_carrito["name"] == productoEsperado["name"] and productoCarrito["price"] == productoEsperado["price"]):
                encontrado = True
                break
        
        
        assert encontrado, f"Producto Incorrecto o Faltante{productoEsperado["name"]}"