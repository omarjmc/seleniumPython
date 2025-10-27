import pytest
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.chrome.options import Options
from typing import Generator
from selenium.webdriver.remote.webdriver import WebDriver

@pytest.fixture(scope="function")
def driver() -> Generator[WebDriver, None, None]:
    opts = Options()
    # Descomenta la siguiente línea para ejecutar en headless (útil en CI)
    # opts.add_argument("--headless=new")
    opts.add_argument("--no-sandbox")
    opts.add_argument("--disable-dev-shm-usage")

    service = Service(ChromeDriverManager().install())
    drv = webdriver.Chrome(service=service, options=opts)
    yield drv
    drv.quit()
