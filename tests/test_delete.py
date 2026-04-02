import time
from pages.login_page import LoginPage
from pages.dashboard_page import DashboardPage
from utils.driver import get_driver

def test_eliminar_usuario():
    driver = get_driver()

    login = LoginPage(driver)
    login.open()
    login.login("admin", "1234")

    dashboard = DashboardPage(driver)
    dashboard.go_to_create()
    dashboard.create_user("anny", "anny@gmail.com")
    
    time.sleep(3)

    dashboard.delete_user()
    
    driver.quit()