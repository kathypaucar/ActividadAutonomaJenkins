from selenium import webdriver
from selenium.webdriver.edge.service import Service
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait
import time

service = Service(executable_path="msedgedriver.exe")
driver = webdriver.Edge(service=service)

driver.get("https://www.saucedemo.com/")
#time.sleep(2)
WebDriverWait(driver, 10).until(
    EC.presence_of_element_located((By.XPATH, '//input[@placeholder="Username"]'))
)

username_input = driver.find_element(By.XPATH, '//input[@placeholder="Username"]')
print(username_input)
username_input.send_keys("standard_user")
time.sleep(2)

username_input = driver.find_element(By.XPATH, '//input[@name="password"]')
username_input.send_keys("secret_sauce")

boton_login = driver.find_element(By.XPATH, '//input[contains(@value, "Login")]')
boton_login.click()

#time.sleep(3)
WebDriverWait(driver, 10).until(
    EC.presence_of_element_located((By.XPATH, '//div[contains(text(), "T-Shirt")]/../../..//button[contains(text(), "Add")]'))
)

boton_agregar = driver.find_element(By.XPATH, '//div[contains(text(), "T-Shirt")]/../../..//button[contains(text(), "Add")]')
boton_agregar.click()

# AQUI MIO

WebDriverWait(driver, 10).until(
    EC.presence_of_element_located((By.XPATH, '//div[contains(text(), "Jacket")]/../../..//button[contains(text(), "Add")]'))
)

boton_agregar = driver.find_element(By.XPATH, '//div[contains(text(), "Jacket")]/../../..//button[contains(text(), "Add")]')
boton_agregar.click()

WebDriverWait(driver, 10).until(
    EC.presence_of_element_located((By.XPATH, '//div[contains(text(), "Backpack")]/../../..//button[contains(text(), "Add")]'))
)

boton_agregar = driver.find_element(By.XPATH, '//div[contains(text(), "Backpack")]/../../..//button[contains(text(), "Add")]')
boton_agregar.click()

time.sleep(5)

anchor_carrito = driver.find_element(By.XPATH, '//*[@id="shopping_cart_container"]/a')
anchor_carrito.click()

time.sleep(5)

boton_checkout = driver.find_element(By.XPATH, '//button[@name="checkout"]')
boton_checkout.click()

time.sleep(10)