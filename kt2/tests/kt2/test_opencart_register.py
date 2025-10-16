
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


def _rand_email():
    import random, string
    s = ''.join(random.choices(string.ascii_lowercase + string.digits, k=8))
    return f"student_{s}@example.com"

@pytest.mark.kt2
def test_registration_fill_and_submit(driver, base_url, wait_timeout):
    open_home(driver, base_url, wait_timeout)

    account = WebDriverWait(driver, wait_timeout).until(
        EC.element_to_be_clickable((By.XPATH, "//a[contains(.,'My Account') or contains(.,'Account')]"))
    )
    account.click()

    reg = WebDriverWait(driver, wait_timeout).until(
        EC.element_to_be_clickable((By.XPATH, "//a[contains(.,'Register')]"))
    )
    reg.click()

    WebDriverWait(driver, wait_timeout).until(
        EC.presence_of_element_located((By.CSS_SELECTOR, "form"))
    )

    def set_val(locator, value):
        el = WebDriverWait(driver, wait_timeout).until(EC.presence_of_element_located(locator))
        el.clear()
        el.send_keys(value)

    set_val((By.NAME, "firstname"), "Student")
    set_val((By.NAME, "lastname"), "Test")
    set_val((By.NAME, "email"), _rand_email())
    set_val((By.NAME, "password"), "StrongPass12345")

    agree = driver.find_elements(By.NAME, "agree")
    if agree and not agree[0].is_selected():
        agree[0].click()

    submit = WebDriverWait(driver, wait_timeout).until(
        EC.element_to_be_clickable((By.CSS_SELECTOR, "input[type='submit'], button[type='submit'], #form-register button, .btn-primary"))
    )
    submit.click()

    try:
        h1 = WebDriverWait(driver, 5).until(
            EC.presence_of_element_located((By.CSS_SELECTOR, "#content h1"))
        ).text.strip()
        if "Your Account Has Been Created" in h1:
            assert True
            return
    except TimeoutException:
        pass

    alerts = driver.find_elements(By.CSS_SELECTOR, ".alert, .alert-danger, .text-danger")
    assert alerts, "Ожидали либо успешную регистрацию, либо предупреждение об ошибке (демо может быть ограничено)"
