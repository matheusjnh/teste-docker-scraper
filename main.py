import os
import undetected_chromedriver as uc
from selenium.webdriver.common.by import By
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from decouple import config

CHROMEDRIVER_PATH = config("CHROMEDRIVER_PATH")
GOOGLE_CHROME_PATH = config("GOOGLE_CHROME_PATH")

options = uc.ChromeOptions()
options.add_argument("--no-sandbox")
options.add_argument("--disable-dev-shm-usage")
options.add_argument("--disable-gpu")
options.add_argument("--no-zygote")
options.add_argument("--headless=new")
driver = uc.Chrome(
    options=options,
    driver_executable_path=CHROMEDRIVER_PATH,
    browser_executable_path=GOOGLE_CHROME_PATH,
)

print(CHROMEDRIVER_PATH)
print(GOOGLE_CHROME_PATH)

os.makedirs("screenshoots", exist_ok=True)

driver.get("https://www.cpfl.com.br/login")
wait = WebDriverWait(driver, 60)
wait.until(EC.element_to_be_clickable((By.ID, "signInName"))).send_keys(
    config("CPFL_EMAIL")
)
driver.find_element(By.ID, "password").send_keys(config("CPFL_PASSWORD"))
wait.until(EC.element_to_be_clickable((By.ID, "next"))).click()
print("Efetuando login...")
url_atual = driver.current_url
wait.until(EC.url_changes(url_atual))
driver.get_screenshot_as_file("./screenshoots/image.png")
print("Login efetuado!")
