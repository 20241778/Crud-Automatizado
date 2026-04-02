import sys
import os

sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))



from utils.driver import get_driver
from pages.login_page import LoginPage
import time

def test_login_correcto():
    driver = get_driver()
    
    login = LoginPage(driver)
    login.open()
    login.login("admin", "1234")

    time.sleep(2)

    assert "dashboard" in driver.current_url

    driver.quit()