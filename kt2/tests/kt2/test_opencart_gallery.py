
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
def test_click_product_and_switch_images(driver, base_url, wait_timeout):
    open_home(driver, base_url, wait_timeout)
    first_product = WebDriverWait(driver, wait_timeout).until(
        EC.element_to_be_clickable((By.CSS_SELECTOR, ".product-thumb a[href*='product']"))
    )
    first_product.click()

    WebDriverWait(driver, wait_timeout).until(
        EC.presence_of_element_located((By.CSS_SELECTOR, ".product-content, .product-thumb, #content"))
    )

    thumbs = driver.find_elements(By.CSS_SELECTOR, "a[data-bs-toggle='image'], .image-additional a, .thumbnails a")
    main_img = driver.find_elements(By.CSS_SELECTOR, ".product-images img, .image a img, #content .thumbnails li img, .img-thumbnail")
    if not thumbs or len(thumbs) < 2 or not main_img:
        pytest.skip("Недостаточно миниатюр для переключения изображений на данном продукте")

    main_before = None
    for img in main_img:
        src = img.get_attribute("src")
        if src and "cache" in src:
            main_before = src
            break
    if not main_before and main_img:
        main_before = main_img[0].get_attribute("src")

    thumbs[1].click()
    time.sleep(1.0)

    main_img_after = driver.find_elements(By.CSS_SELECTOR, ".product-images img, .image a img, #content .thumbnails li img, .img-thumbnail")
    main_after = None
    for img in main_img_after:
        src = img.get_attribute("src")
        if src and "cache" in src:
            main_after = src
            break
    if not main_after and main_img_after:
        main_after = main_img_after[0].get_attribute("src")

    assert main_after and main_after != main_before, "Ожидали, что при клике на миниатюру изменится основное изображение"
