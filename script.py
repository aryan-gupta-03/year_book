from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from webdriver_manager.chrome import ChromeDriverManager
import os
import csv
import base64

print("hello")
# Constants
PREFIX = '1MS21CS'
START = 1
END = 143
CSV_PATH = 'results.csv'
IMG_DIR = 'images'

# Create image directory if not exists
os.makedirs(IMG_DIR, exist_ok=True)

# Format USN like 1MS21CS001
def format_usn(num):
    return f"{PREFIX}{num:03d}"

# Save base64 image from src="data:image/JPG;base64,..."
def save_base64_image(base64_src, usn):
    try:
        if base64_src.startswith("data:image"):
            header, encoded = base64_src.split(",", 1)
            img_data = base64.b64decode(encoded)
            img_path = os.path.join(IMG_DIR, f"{usn}.jpg")
            with open(img_path, "wb") as f:
                f.write(img_data)
            return img_path
    except Exception as e:
        print(f"Image save failed for {usn}: {e}")
    return ""

def main():
    options = webdriver.ChromeOptions()
    options.add_argument("--start-maximized")
    driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()), options=options)
    print("s1")
    driver.get('https://exam.msrit.edu/')

    # Enter first USN before CAPTCHA solved
    usn_input = WebDriverWait(driver, 20).until(
        EC.element_to_be_clickable((By.NAME, 'usn'))
    )
    first_usn = format_usn(START)
    usn_input.clear()
    usn_input.send_keys(first_usn)

    print("Please solve the CAPTCHA and submit the form on the browser now.")
    input("After page loads with results, press Enter here...")

    with open(CSV_PATH, 'w', newline='', encoding='utf-8') as file:
        writer = csv.writer(file)
        writer.writerow(['USN', 'Name', 'ImagePath'])

        # Scrape data for first USN (already loaded)
        try:
            name_elem = WebDriverWait(driver, 10).until(
                EC.presence_of_element_located((By.CSS_SELECTOR, "div.stu-data1 h3"))
            )
            name = name_elem.text.strip()
            img_elem = driver.find_element(By.CSS_SELECTOR, "div.stu-data1 img")
            img_base64 = img_elem.get_attribute('src')
            img_path = save_base64_image(img_base64, first_usn)
            usn_elem = driver.find_element(By.CSS_SELECTOR, "div.stu-data2 h2")
            usn_text = usn_elem.text.strip()

            writer.writerow([usn_text, name, img_path])
            print(f"✔ Scraped: {usn_text} | {name}")
        except Exception as e:
            print(f"❌ Failed for {first_usn}: {e}")
            writer.writerow([first_usn, '', ''])

        # Loop through remaining USNs
        for i in range(START + 1, END + 1):
            usn = format_usn(i)
            try:
                # Wait for input box to be clickable and fresh element
                usn_input = WebDriverWait(driver, 10).until(
                    EC.element_to_be_clickable((By.NAME, 'usn'))
                )
                usn_input.clear()
                usn_input.send_keys(usn)

                # Find submit button fresh and click
                submit_btn = WebDriverWait(driver, 10).until(
                    EC.element_to_be_clickable((By.XPATH, "//input[@type='submit']"))
                )
                submit_btn.click()

                # Wait for new results to load
                WebDriverWait(driver, 10).until(
                    EC.presence_of_element_located((By.CSS_SELECTOR, "div.stu-data1 h3"))
                )

                # Scrape name and image fresh
                name_elem = driver.find_element(By.CSS_SELECTOR, "div.stu-data1 h3")
                name = name_elem.text.strip()
                img_elem = driver.find_element(By.CSS_SELECTOR, "div.stu-data1 img")
                img_base64 = img_elem.get_attribute('src')
                img_path = save_base64_image(img_base64, usn)
                usn_elem = driver.find_element(By.CSS_SELECTOR, "div.stu-data2 h2")
                usn_text = usn_elem.text.strip()

                writer.writerow([usn_text, name, img_path])
                print(f"✔ Scraped: {usn_text} | {name}")

            except Exception as e:
                print(f"❌ Failed for {usn}: {e}")
                writer.writerow([usn, '', ''])

    driver.quit()
    print("\n✅ Scraping completed!")

main()