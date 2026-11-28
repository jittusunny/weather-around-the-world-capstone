
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

# Start Chrome using Selenium Manager
driver = webdriver.Chrome()

try:
    driver.get("https://www.timeanddate.com/weather/")

    WebDriverWait(driver, 20).until(
        EC.presence_of_element_located((By.TAG_NAME, "table"))
    )

    table = driver.find_element(By.TAG_NAME, "table")

    rows = table.find_elements(By.TAG_NAME, "tr")

    for row in rows[1:4]:
        print("\nROW HTML:")
        print(row.get_attribute("outerHTML"))
finally:
    driver.quit()
