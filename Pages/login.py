from selenium.webdriver.common.by import By
from selenium.webdriver.common.action_chains import ActionChains

class Login:
    def __init__(self,driver):
        self.driver = driver
        self.simple = "simple"
        self.accept = "accept"
        self.drag = "drag"
        self.drop ="drop"
        self.name - "name"


        def Acceptt(self):
            self.driver.find_element(By.ID,self.accept).click()
        
        def Drag_and_Drop(self):
            source = self.driver.find_element(By.ID, self.drag)
            target = self.driver.find_element(By.ID, self.drop)

            AutoChains(self.driver).drag_and_drop(source,target).perform()
        

        def name(self, name):
            self.driver.find_element(By.ID, self.name).send_keys(name)

        