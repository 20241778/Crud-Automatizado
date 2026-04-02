import sys
import os
import time

sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from utils.driver import get_driver
from pages.login_page import LoginPage
from pages.dashboard_page import DashboardPage

def test_editar_usuario():
    driver = get_driver()

    login = LoginPage(driver)
    login.open()
    login.login("admin", "1234")

    time.sleep(3)

    dashboard = DashboardPage(driver)
    dashboard.go_to_create()

    time.sleep(3)
    dashboard.create_user("roberto", "roberto@hotmail.com")

    time.sleep(3)

    dashboard.edit_user()

    time.sleep(3)

    dashboard.update_user("Editado", "editado@.com")

    time.sleep(3)

    assert "Editado" in driver.page_source

    driver.quit()