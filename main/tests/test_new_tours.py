from main.source.utils.driver_factory import get_driver
from main.source.objects.new_tours_objects import NewToursLoginPage as newToursLogin
from main.source.objects.new_tours_register import NewToursRegisterPage as newToursRegister

driver = get_driver()

def test_new_tours_login_page():
    driver.get("https://demo.guru99.com/test/newtours/")
    newToursLogin.register_link.click()
    newToursRegister.first_name.send_keys("John")
    newToursRegister.last_name.send_keys("Doe")