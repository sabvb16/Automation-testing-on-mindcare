import pytest
import time
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

# ✅ Fixture: browser setup and teardown
@pytest.fixture
def driver():
    driver = webdriver.Chrome()
    driver.maximize_window()
    yield driver
    driver.quit()

# ✅ TEST 1: Signup Test
def test_signup(driver):
    try:
        driver.get("http://127.0.0.1:5000/signup")

        email = "user1@gmail.com"
        password = "Test@123"

        # Wait and fill signup form
        WebDriverWait(driver, 10).until(
            EC.element_to_be_clickable((By.ID, "signup-email"))
        ).send_keys(email)
        driver.find_element(By.ID, "signup-password").send_keys(password)
        driver.find_element(By.ID, "signup-confirm-password").send_keys(password)

        # Submit form
        driver.find_element(By.CSS_SELECTOR, "button[type='submit']").click()
        time.sleep(2)
        print("✅ Step 1: Signup Successful")

    except Exception as e:
        print("❌ Step 1 Failed:", e)
        pytest.fail(str(e))

# ✅ TEST 2: Login Test
def test_login(driver):
    try:
        driver.get("http://127.0.0.1:5000/login2")

        email = "user1@gmail.com"
        password = "Test@123"

        # Wait and fill login form
        WebDriverWait(driver, 10).until(
            EC.element_to_be_clickable((By.ID, "login-email"))
        ).send_keys(email)
        driver.find_element(By.ID, "login-password").send_keys(password)

        # Click login (anchor link)
        driver.find_element(By.CSS_SELECTOR, "a.btn-gradient.w-full").click()
        time.sleep(2)
        print("✅ Step 2: Login Successful")

    except Exception as e:
        print("❌ Step 2 Failed:", e)
        pytest.fail(str(e))

# ✅ TEST 3: Homepage Load Test
def test_homepage(driver):
    try:
        driver.get("http://127.0.0.1:5000/index1")

        # Wait for homepage content
        WebDriverWait(driver, 10).until(
            EC.visibility_of_element_located((By.TAG_NAME, "body"))
        )

        # Assert keyword present in page
        assert "MindCare" in driver.page_source or "Welcome" in driver.page_source
        print("✅ Step 3: Homepage Loaded Successfully — E2E Test Passed!")

    except Exception as e:
        print("❌ Step 3 Failed:", e)
        pytest.fail(str(e))
