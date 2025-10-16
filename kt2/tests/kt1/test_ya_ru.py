import pytest
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

@pytest.mark.kt1
def test_yaru_search_input_present(driver, base_url, wait_timeout):
    driver.get(base_url)
    # Ожидаем появления поля ввода поиска (на ya.ru обычно name="text")
    WebDriverWait(driver, wait_timeout).until(
        EC.presence_of_element_located((By.NAME, "text"))
    )
    # Дополнительно убеждаемся, что страница загрузилась (заголовок непустой)
    assert driver.title is not None and driver.title.strip() != ""