from selenium.webdriver.common.by import By


class Alert:
    def __init__ (self,driver):
        self.driver = driver
        self.alertBtn = "alert"
        self.promptBtn = "prompt"

    

    def alert(self):
        self.driver.find_element(By.ID, self.alertBtn).click()
        self.driver.switch_to.alert.accept()

    def prompt(self,key):
        alert= self.driver.find_element(By.ID, self.promptBtn).click()
        alert.send_keys(key)
        alert.accept()
