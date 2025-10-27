from selenium.webdriver.common.by import By
from utils.driver_factory import get_driver

driver = get_driver()

def locate_element(locator_type, locator_value):
    """Localiza y devuelve un elemento usando Selenium WebDriver.

    Args:
        driver: instancia de Selenium WebDriver.
        locator_type: tipo de localizador (id, name, xpath, css, class, tag, link, partiallink).
        locator_value: valor del localizador.

    Returns:
        WebElement encontrado.

    Raises:
        ValueError: si `locator_type` no es reconocido.
    """
    match locator_type.lower():
        case "id":
            return driver.find_element(By.ID, locator_value)
        case "name":
            return driver.find_element(By.NAME, locator_value)
        case "xpath":
            return driver.find_element(By.XPATH, locator_value)
        case "css":
            return driver.find_element(By.CSS_SELECTOR, locator_value)
        case "class":
            return driver.find_element(By.CLASS_NAME, locator_value)
        case "tag":
            return driver.find_element(By.TAG_NAME, locator_value)
        case "link":
            return driver.find_element(By.LINK_TEXT, locator_value)
        case "partiallink":
            return driver.find_element(By.PARTIAL_LINK_TEXT, locator_value)
        case _:
            raise ValueError(f"Tipo de localizador desconocido: {locator_type}")