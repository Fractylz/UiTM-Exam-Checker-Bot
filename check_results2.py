import smtplib
import ssl
from email.message import EmailMessage
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from webdriver_manager.chrome import ChromeDriverManager
import time

# Email Configuration
SMTP_SERVER = "smtp.gmail.com"
SMTP_PORT = 465  # Use 587 if using STARTTLS instead of SSL
SENDER_EMAIL = "ariffnorhisham25@gmail.com"  # Replace with your email
SENDER_PASSWORD = "wczq blhv bctz mprz"  # Use an App Password for Gmail
RECEIVER_EMAIL = "ariffnorhishambusiness@gmail.com"  # Replace with recipient's email

# Setup Chrome WebDriver
service = Service(ChromeDriverManager().install())
options = webdriver.ChromeOptions()
# options.add_argument("--headless")  # Uncomment for headless mode
options.add_argument("--no-sandbox")
options.add_argument("--disable-dev-shm-usage")

driver = webdriver.Chrome(service=service, options=options)

# Log storage
logs = []


def log_message(message, level="INFO"):
    """Store logs and print them."""
    log_entry = f"[{level}] {message}"
    logs.append(log_entry)
    print(log_entry)


try:
    log_message("Opening website...")
    driver.get("https://mystudent.uitm.edu.my/login")

    log_message("Clicking iStudent login option...")
    istudent_button = driver.find_element(By.XPATH, "//a[@href='#istudent-tab']")
    istudent_button.click()
    time.sleep(2)

    log_message("Entering login details...")
    username = driver.find_element(By.NAME, "username")
    password = driver.find_element(By.NAME, "password")

    username.send_keys("2022172865")  # Replace with your student number
    password.send_keys("Ariffsapgam25!")  # Replace with your password
    password.send_keys(Keys.RETURN)
    time.sleep(5)

    log_message("Waiting for 'Keputusan Peperiksaan' button...")
    WebDriverWait(driver, 10).until(
        EC.element_to_be_clickable((By.XPATH, "//a[@href='/result']"))
    )
    log_message("Logged in successfully.", "SUCCESS")

    log_message("Clicking 'Keputusan Peperiksaan' button...")
    exam_result_button = driver.find_element(By.XPATH, "//a[@href='/result']")
    driver.execute_script("arguments[0].click();", exam_result_button)
    time.sleep(2)

    # Wait for results to be available
    log_message("Checking if results are available...")
    max_attempts = 15
    attempt = 0

    while attempt < max_attempts:
        try:
            waiting_message = WebDriverWait(driver, 5).until(
                EC.presence_of_element_located((By.XPATH, "//p[@class='profile-mb-0']"))
            )
            text = waiting_message.text.strip()

            if "KEPUTUSAN PEPERIKSAAN BOLEH DIAKSES" in text:
                log_message(
                    f"Exam results not available yet. Retrying in 5 seconds... ({attempt+1}/{max_attempts})"
                )
                time.sleep(5)
                driver.refresh()
                time.sleep(5)  # ✅ Added delay for proper page loading
                attempt += 1
                continue
            else:
                log_message("Results are available! Taking screenshot...", "SUCCESS")
                break
        except:
            log_message("Results page loaded, but no waiting message found.", "SUCCESS")
            break

    # Take a screenshot
    screenshot_path = "exam_results.png"
    driver.save_screenshot(screenshot_path)
    log_message(f"Screenshot saved as {screenshot_path}", "SUCCESS")

except Exception as e:
    log_message(f"Error: {str(e)}", "ERROR")

finally:
    driver.quit()

    # Save logs to a file
    log_file_path = "execution_logs.txt"
    with open(log_file_path, "w") as log_file:
        log_file.write("\n".join(logs))
    log_message(f"Logs saved to {log_file_path}", "SUCCESS")


# Send Email Function
def send_email():
    log_message("Sending email...")

    msg = EmailMessage()
    msg["Subject"] = "Exam Results Screenshot & Logs"
    msg["From"] = SENDER_EMAIL
    msg["To"] = RECEIVER_EMAIL
    msg.set_content(
        "Here is the screenshot of your exam results along with the execution logs."
    )

    # Attach the screenshot
    with open(screenshot_path, "rb") as f:
        file_data = f.read()
        msg.add_attachment(
            file_data, maintype="image", subtype="png", filename="exam_results.png"
        )

    # Attach the log file
    with open(log_file_path, "rb") as f:
        file_data = f.read()
        msg.add_attachment(
            file_data, maintype="text", subtype="plain", filename="execution_logs.txt"
        )

    # Send the email
    context = ssl.create_default_context()
    with smtplib.SMTP_SSL(SMTP_SERVER, SMTP_PORT, context=context) as server:
        server.login(SENDER_EMAIL, SENDER_PASSWORD)
        server.send_message(msg)

    log_message("Email sent successfully!", "SUCCESS")


# Call the function to send the email
send_email()
