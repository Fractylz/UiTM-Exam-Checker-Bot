from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from webdriver_manager.chrome import ChromeDriverManager
import time

# Setup Chrome WebDriver
print("[INFO] Setting up WebDriver...")
service = Service(ChromeDriverManager().install())
options = webdriver.ChromeOptions()
# options.add_argument("--headless")  # Uncomment for headless mode
options.add_argument("--no-sandbox")
options.add_argument("--disable-dev-shm-usage")

driver = webdriver.Chrome(service=service, options=options)

try:
    print("[INFO] Opening MyStudent login page...")
    driver.get("https://mystudent.uitm.edu.my/result")

    # Wait for the page to load
    print("[INFO] Waiting for the iStudent tab to be clickable...")
    WebDriverWait(driver, 10).until(
        EC.element_to_be_clickable((By.XPATH, "//a[@href='#istudent-tab']"))
    )

    # Click on the 'iStudent' login option
    print("[INFO] Clicking on iStudent tab...")
    istudent_button = driver.find_element(By.XPATH, "//a[@href='#istudent-tab']")
    driver.execute_script("arguments[0].click();", istudent_button)  # JavaScript click
    time.sleep(2)  # Wait for the login form to appear

    # Debug: Check if the login form appears
    print("[INFO] Checking if the login form is present...")
    try:
        username = driver.find_element(By.NAME, "username")
        password = driver.find_element(By.NAME, "password")
        print("[SUCCESS] Login form detected.")
    except:
        print("[ERROR] Login form NOT found. Check if the form loads properly.")

    # Fill in login details
    print("[INFO] Entering login credentials...")
    username.send_keys("2022172865")  # Replace with actual student number
    password.send_keys("Ariffsapgam25!")  # Replace with actual password

    print("[INFO] Submitting login form...")
    password.send_keys(Keys.RETURN)  # Press Enter to submit

    # Scan the landing page for the "Keputusan Peperiksaan" button
    print("[INFO] Waiting for the 'Keputusan Peperiksaan' tab to be clickable...")
    WebDriverWait(driver, 10).until(
        EC.element_to_be_clickable((By.XPATH, "//a[@href='/result']"))
    )

    print("[SUCCESS] Logged in successfully.")

    # Click on the 'Keputusan Peperiksaan' button
    print("[INFO] Clicking on 'Keputusan Peperiksaan' button...")
    exam_result_button = driver.find_element(By.XPATH, "//a[@href='/result']")
    driver.execute_script(
        "arguments[0].click();", exam_result_button
    )  # JavaScript click
    time.sleep(2)  # Wait for the login form to appear

    # # Wait for login to complete
    # print("[INFO] Waiting for the results page to load...")
    # WebDriverWait(driver, 10).until(
    #     EC.presence_of_element_located(
    #         (By.XPATH, "//h1[contains(text(), 'MyStudent')]")
    #     )
    # )

    # Take a screenshot
    print("[INFO] Taking screenshot...")
    driver.save_screenshot("exam_results.png")
    print("[SUCCESS] Screenshot saved as exam_results.png")

except Exception as e:
    print("[ERROR] An exception occurred:", str(e))

finally:
    print("[INFO] Closing WebDriver...")
    driver.quit()
