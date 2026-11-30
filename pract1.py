import time 
from Pages.login import Login
from Pages.alert import Alert
from selenium import webdriver


driver = webdriver.Chrome()
driver.maximize_window()
driver.get("LOGINURL")

login = Login(driver)
login.accept()
login.
report = Alert(driver)

driver.quit