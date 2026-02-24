import sys
import time
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

CHROMEDRIVER_PATH = "chromedriver.exe"  # update path if needed


def spinner(seconds=1.2, text="Searching"):
    frames = ["|", "/", "-", "\\"]
    end = time.time() + seconds
    i = 0
    while time.time() < end:
        sys.stdout.write(f"\r{text}... {frames[i % len(frames)]}")
        sys.stdout.flush()
        time.sleep(0.12)
        i += 1
    sys.stdout.write("\r" + " " * (len(text) + 10) + "\r")


def search_bing(query):
    service = Service(executable_path=CHROMEDRIVER_PATH)
    driver = webdriver.Chrome(service=service)
    wait = WebDriverWait(driver, 15)

    # 1) Open Bing homepage
    driver.get("https://www.bing.com/")

    # 2) Wait for search box, type query, submit
    box = wait.until(EC.element_to_be_clickable((By.ID, "sb_form_q")))
    box.clear()
    box.send_keys(query)
    box.send_keys(Keys.ENTER)

    # 3) Wait for results
    wait.until(EC.presence_of_element_located((By.CSS_SELECTOR, "li.b_algo")))

    # 4) Print top 5 results
    print("\nTop Bing results:\n")
    results = driver.find_elements(By.CSS_SELECTOR, "li.b_algo")

    count = 0
    for r in results:
        try:
            a = r.find_element(By.CSS_SELECTOR, "h2 a")
            title = a.text.strip()
            link = a.get_attribute("href")
            if title and link:
                count += 1
                print(f"{count}. {title}\n   {link}\n")
            if count == 5:
                break
        except Exception:
            continue

    return driver


def main():
    print("CLI Bing Search Bot")
    print("Type a query. Type 'exit' to quit.\n")

    driver = None
    try:
        while True:
            query = input("Search> ").strip()
            if not query:
                continue
            if query.lower() in {"exit", "quit"}:
                break

            spinner(1.0, "Searching Bing")

            if driver:
                try:
                    driver.quit()
                except Exception:
                    pass

            driver = search_bing(query)

    finally:
        if driver:
            try:
                driver.quit()
            except Exception:
                pass
        print("Done.")


if __name__ == "__main__":
    main()