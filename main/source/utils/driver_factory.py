import selenium.webdriver as webdriver
from selenium.webdriver.remote.webdriver import WebDriver

class DriverFactory:
    """Implementación del patrón Singleton para WebDriver."""
    _instance: WebDriver = None

    @classmethod
    def get_driver(cls) -> WebDriver:
        """
        Crea y devuelve una única instancia de Selenium WebDriver para Chrome.
        Si ya existe una instancia, la devuelve en lugar de crear una nueva.
        """
        if cls._instance is None:
            options = webdriver.ChromeOptions()
            # Puedes agregar opciones adicionales aquí si es necesario
            cls._instance = webdriver.Chrome(options=options)
        return cls._instance

    @classmethod
    def quit_driver(cls):
        """
        Cierra el driver y limpia la instancia.
        """
        if cls._instance is not None:
            cls._instance.quit()
            cls._instance = None