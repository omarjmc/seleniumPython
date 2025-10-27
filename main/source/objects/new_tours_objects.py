from utils.base_functions import locate_element
from selenium.webdriver.remote.webdriver import WebDriver as driver

class NewToursLoginPage:
    """Representa la página de login de New Tours y sus elementos."""
    user_name = locate_element(driver, "name", "userName")
    password = locate_element(driver, "name", "password")
    login_button = locate_element(driver, "name", "submit")
    register_link = locate_element(driver, "link", "REGISTER")