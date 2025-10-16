import pytest
from selenium import webdriver
from selenium.webdriver.chrome.service import Service as ChromeService
from selenium.webdriver.firefox.service import Service as FirefoxService
from selenium.webdriver.chrome.options import Options as ChromeOptions
from selenium.webdriver.firefox.options import Options as FirefoxOptions
from webdriver_manager.chrome import ChromeDriverManager
from webdriver_manager.firefox import GeckoDriverManager

def pytest_addoption(parser):
    parser.addoption("--browser", action="store", default="chrome", help="Browser: chrome or firefox")
    parser.addoption("--headless", action="store_true", help="Run in headless mode")
    parser.addoption("--base-url", action="store", default="https://ya.ru", help="Base URL for tests")
    parser.addoption("--wait", action="store", type=int, default=10, help="Explicit wait timeout in seconds")

@pytest.fixture(scope="session")
def base_url(pytestconfig):
    return pytestconfig.getoption("--base-url")

@pytest.fixture(scope="session")
def wait_timeout(pytestconfig):
    return int(pytestconfig.getoption("--wait"))

@pytest.fixture
def driver(pytestconfig):
    browser = pytestconfig.getoption("--browser").lower()
    headless = bool(pytestconfig.getoption("--headless"))

    if browser == "chrome":
        options = ChromeOptions()
        if headless:
            options.add_argument("--headless=new")
        options.add_argument("--no-sandbox")
        options.add_argument("--disable-dev-shm-usage")
        service = ChromeService(ChromeDriverManager().install())
        driver = webdriver.Chrome(service=service, options=options)
    elif browser == "firefox":
        options = FirefoxOptions()
        if headless:
            options.add_argument("-headless")
        service = FirefoxService(GeckoDriverManager().install())
        driver = webdriver.Firefox(service=service, options=options)
    else:
        raise pytest.UsageError(f"Unsupported browser: {browser}")

    driver.set_window_size(1280, 900)
    yield driver
    driver.quit()