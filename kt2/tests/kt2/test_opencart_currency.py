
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
def test_change_currency_usd_to_eur_and_back(driver, base_url, wait_timeout):
    open_home(driver, base_url, wait_timeout)

    currency_toggle = WebDriverWait(driver, wait_timeout).until(
        EC.element_to_be_clickable((By.CSS_SELECTOR, "form#form-currency, .btn-group > button[title='Currency'], .dropdown [data-bs-toggle='dropdown']"))
    )
    currency_toggle.click()

    def click_currency(symbols):
        for sym in symbols:
            items = driver.find_elements(By.XPATH, "//a[normalize-space()='"+sym+"']|//button[normalize-space()='"+sym+"']|//li/a[span[normalize-space()='"+sym+"']]")
            if items:
                items[0].click()
                return True
        return False

    assert click_currency(["€ Euro","€","EUR"]), "Не удалось выбрать EUR"
    WebDriverWait(driver, wait_timeout).until(
        EC.presence_of_element_located((By.XPATH, "//*[contains(text(),'€')]"))
    )

    currency_toggle = WebDriverWait(driver, wait_timeout).until(
        EC.element_to_be_clickable((By.CSS_SELECTOR, "form#form-currency, .btn-group > button[title='Currency'], .dropdown [data-bs-toggle='dropdown']"))
    )
    currency_toggle.click()
    assert click_currency(["$ US Dollar","$","USD"]), "Не удалось выбрать USD"
    WebDriverWait(driver, wait_timeout).until(
        EC.presence_of_element_located((By.XPATH, "//*[contains(text(),'$')]"))
    )
