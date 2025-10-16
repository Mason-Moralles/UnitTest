
import pytest
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import TimeoutException
import random, string, time

def open_home(driver, base_url, wait_timeout):
    driver.get(base_url)
    WebDriverWait(driver, wait_timeout).until(
        EC.presence_of_element_located((By.CSS_SELECTOR, "header"))
    )


@pytest.mark.kt2
def test_search_from_home(driver, base_url, wait_timeout):
    open_home(driver, base_url, wait_timeout)

    search_input = WebDriverWait(driver, wait_timeout).until(
        EC.presence_of_element_located((By.CSS_SELECTOR, "input[name='search'], #search input"))
    )
    search_input.clear()
    search_input.send_keys("phone")

    btn = driver.find_elements(By.CSS_SELECTOR, "#search button, form[aria-label='Search'] button, button[type='button'][form='search']")
    if btn:
        btn[0].click()
    else:
        search_input.submit()

    content = WebDriverWait(driver, wait_timeout).until(
        EC.presence_of_element_located((By.CSS_SELECTOR, "#content"))
    ).text
    assert any(s in content for s in ["Search", "Results", "No results", "Products meeting the search criteria"]), \
        "Ожидали страницу результатов поиска или сообщение об отсутствии результатов"
