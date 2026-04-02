from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

class DashboardPage:

    def __init__(self, driver):
        self.driver = driver

    def go_to_create(self):
     WebDriverWait(self.driver, 10).until(
        EC.element_to_be_clickable((By.PARTIAL_LINK_TEXT, "Crear"))
    ).click()

    def create_user(self, name, email):
        self.driver.find_element(By.NAME, "name").send_keys(name)
        self.driver.find_element(By.NAME, "email").send_keys(email)
        self.driver.find_element(By.TAG_NAME, "button").click()
      
      
    def edit_user(self):
     self.driver.find_element(By.XPATH, "//a[contains(@href, '/edit/')]").click()

    def update_user(self, name, email):
     name_input = self.driver.find_element(By.NAME, "name")
     email_input = self.driver.find_element(By.NAME, "email")

     name_input.clear()
     name_input.send_keys(name)

     email_input.clear()
     email_input.send_keys(email)

     self.driver.find_element(By.TAG_NAME, "button").click()  
     
    def delete_user(self):
        self.driver.find_element(By.XPATH, "//a[contains(@href, '/delete/')]").click()
        
        
        
        
    
      