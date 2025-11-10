import pytest
import time
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

def test_mindcare_quiz(driver):
    print(f"\n🧠 Running test on: {driver.name.upper()}")

    # Step 1: Open webpage (local file)
    driver.get("file:///Users/sabrinaverma/Documents/SEM 3/Exp5/index1.html")
    time.sleep(3)  # Extra wait for Safari

    # Step 2: Start the quiz
    driver.find_element(By.LINK_TEXT, "Start Free Assessment").click()
    time.sleep(2)
    driver.find_element(By.ID, "start-btn").click()
    time.sleep(2)

    # Step 3: Go through quiz questions
    buttons = [
        ".option-btn:nth-child(1)",
        ".option-btn:nth-child(2)",
        ".option-btn:nth-child(4)",
        ".option-btn:nth-child(2)",
        ".option-btn:nth-child(3)",
        ".option-btn:nth-child(1)",
        ".option-btn:nth-child(4)",
        ".option-btn:nth-child(2)",
        ".option-btn:nth-child(2)",
        ".option-btn:nth-child(4)"
    ]

    for btn in buttons:
        driver.find_element(By.CSS_SELECTOR, btn).click()
        driver.find_element(By.ID, "next-btn").click()
        time.sleep(1.5)

    # ✅ Extra wait after last question (Safari needs more time)
    print("⌛ Waiting for final screen to load (Safari render delay)...")
    time.sleep(5)

    # Step 4: Try to click "Back to Home" with multiple locators
    back_btn = None
    try:
        back_btn = WebDriverWait(driver, 10).until(
            EC.element_to_be_clickable((By.LINK_TEXT, "Back to Home"))
        )
    except:
        try:
            back_btn = WebDriverWait(driver, 10).until(
                EC.element_to_be_clickable((By.PARTIAL_LINK_TEXT, "Home"))
            )
        except:
            try:
                back_btn = WebDriverWait(driver, 10).until(
                    EC.element_to_be_clickable((By.CSS_SELECTOR, "a[href*='index1.html']"))
                )
            except:
                pytest.fail("❌ Safari could not find 'Back to Home' button even after waiting.")

    # ✅ Click and confirm success
    back_btn.click()
    print("✅ Back to Home clicked successfully on", driver.name.upper())

    # Step 5: Wait before closing
    time.sleep(3)
    print(f"✅ Test completed successfully on {driver.name.upper()}!\n")
