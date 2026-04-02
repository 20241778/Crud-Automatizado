import sys
import os
import time

sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from utils.driver import get_driver
from pages.login_page import LoginPage
from pages.dashboard_page import DashboardPage

def test_crear_usuario():
    driver = get_driver()

    login = LoginPage(driver)
    login.open()
    login.login("admin", "1234")

    time.sleep(2)

    dashboard = DashboardPage(driver)
    dashboard.go_to_create()

    time.sleep(1)

    dashboard.create_user("Diego", "diego@.com")

    time.sleep(2)

    assert "Diego" in driver.page_source

    driver.quit()