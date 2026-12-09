import pytest
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait              
from selenium.webdriver.support import expected_conditions as EC     



def test_scn001_tc001_login_valid(driver):
    """SCN_001_TC_001: Login berhasil menggunakan username dan password valid"""
    driver.find_element(By.ID, "username").send_keys("tomsmith")
    driver.find_element(By.ID, "password").send_keys("SuperSecretPassword!")
    driver.find_element(By.CSS_SELECTOR, "button[type='submit']").click()

    WebDriverWait(driver, 10).until(EC.url_contains("/secure"))
    
    pesan = driver.find_element(By.ID, "flash").text
    assert "You logged into a secure area!" in pesan
    assert driver.find_element(By.CSS_SELECTOR, "a.button.secondary.radius").is_displayed()

def test_scn001_tc002_logout_berhasil(driver):
    """SCN_001_TC_002: Logout berhasil setelah user masuk ke Secure Area"""
    driver.find_element(By.ID, "username").send_keys("tomsmith")
    driver.find_element(By.ID, "password").send_keys("SuperSecretPassword!")
    driver.find_element(By.CSS_SELECTOR, "button[type='submit']").click()

    WebDriverWait(driver, 10).until(EC.url_contains("/secure"))

    driver.find_element (By.CSS_SELECTOR, "a.button.secondary.radius").click()
    WebDriverWait(driver, 10).until(EC.url_contains("/login"))

    assert "/login" in driver.current_url
    pesan = driver.find_element(By.ID, "flash").text
    assert "You logged out of the secure area!" in pesan

def test_scn001_tc003_username_invalid(driver):
    """SCN_001_TC_003: Login gagal karena username tidak terdaftar"""
    driver.find_element(By.ID, "username").send_keys("nabila")
    driver.find_element(By.ID, "password").send_keys("SuperSecretPassword!")
    driver.find_element(By.CSS_SELECTOR, "button[type='submit']").click()

    assert "/login" in driver.current_url
    pesan = WebDriverWait(driver, 10).until(EC.visibility_of_element_located((By.ID, "flash"))).text
    assert "Your username is invalid!" in pesan

def test_scn001_tc004_password_invalid(driver):
    """SCN_001_TC_003: Login gagal karena password salah"""
    driver.find_element(By.ID, "username").send_keys("tomsmith")
    driver.find_element(By.ID, "password").send_keys("SalahPass!")
    driver.find_element(By.CSS_SELECTOR, "button[type='submit']").click()

    assert "/login" in driver.current_url
    pesan = driver.find_element(By.ID, "flash").text
    assert "Your password is invalid!" in pesan

def test_scn001_tc005_empty_column(driver):
    """SCN_001_TC_005: Login gagal saat kolom username dan password dikosongkan"""   
    driver.find_element(By.CSS_SELECTOR, "button[type='submit']").click()

    assert "/login" in driver.current_url
    pesan = driver.find_element(By.ID, "flash").text
    assert "Your username is invalid" in pesan

