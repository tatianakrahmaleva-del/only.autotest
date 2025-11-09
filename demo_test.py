import time

from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC

from selenium.webdriver.support.wait import WebDriverWait


def test_driver():
    driver = webdriver.Chrome()
    driver.get("http://only.digital")
    wait = WebDriverWait(driver, 10)

    driver.execute_script("window.scrollTo(0, document.body.scrollHeight);")

    wait.until(EC.text_to_be_present_in_element((By.TAG_NAME, "footer"), "creative"))

    footer = wait.until(EC.presence_of_element_located((By.TAG_NAME, "footer")))

    footer_text = footer.text

    assert "hello@only.digital" in footer_text

    assert "@onlydigitalagency" in footer_text



