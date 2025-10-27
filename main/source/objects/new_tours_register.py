from utils.base_functions import locate_element
from utils.driver_factory import get_driver

driver = get_driver()

class NewToursRegisterPage:
    """Representa la página de registro de New Tours y sus elementos."""
    first_name = locate_element("name", "firstName")
    last_name = locate_element("name", "lastName")
    phone = locate_element("name", "phone")
    email = locate_element("name", "userName")
    address = locate_element("name", "address1")
    city = locate_element("name", "city")
    state = locate_element("name", "state")
    postal_code = locate_element("name", "postalCode")
    country = locate_element("name", "country")
    username = locate_element("name", "email")
    password = locate_element("name", "password")
    confirm_password = locate_element("name", "confirmPassword")
    submit_button = locate_element("name", "submit")