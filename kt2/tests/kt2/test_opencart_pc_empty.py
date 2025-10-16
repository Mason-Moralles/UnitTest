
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
def test_pc_category_is_empty(driver, base_url, wait_timeout):
    open_home(driver, base_url, wait_timeout)

    desktops = WebDriverWait(driver, wait_timeout).until(
        EC.element_to_be_clickable((By.XPATH, "//a[contains(.,'Desktops') or contains(.,'Desktop')]"))
    )
    desktops.click()

    pc_link = WebDriverWait(driver, wait_timeout).until(
        EC.element_to_be_clickable((By.XPATH, "//a[contains(.,'PC') and (contains(@href,'category') or contains(@href,'desktops'))]"))
    )
    pc_link.click()

    empty_msgs = [
        "There are no products to list in this category.",
        "There are no products to display",
        "No products found",
    ]
    content_text = WebDriverWait(driver, wait_timeout).until(
        EC.presence_of_element_located((By.CSS_SELECTOR, "#content"))
    ).text
    assert any(msg in content_text for msg in empty_msgs), "Ожидали сообщение об отсутствии товаров в категории PC"
