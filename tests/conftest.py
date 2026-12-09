import pytest
from pytest_html import extras
from selenium import webdriver

@pytest.fixture
def driver():
    browser = webdriver.Chrome()
    browser.maximize_window()
    browser.get("https://the-internet.herokuapp.com/login")
    yield browser
    browser.quit()

@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item, call):
    outcome = yield
    report = outcome.get_result()
    extra = getattr(report, "extras", [])
    
    # Ambil screenshot saat fase pengujian utama ('call') selesai
    if report.when == "call":
        browser = item.funcargs.get("driver")
        if browser:
            screenshot_base64 = browser.get_screenshot_as_base64()
            extra.append(extras.image(screenshot_base64, mime_type="image/png"))
        report.extras = extra
