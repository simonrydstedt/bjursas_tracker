"""Debug script to investigate the CityBreak API on Björsäs site."""

import time
import json
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.common.action_chains import ActionChains
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

BASE_URL = "https://boka.bjursas.com/stays?gc-0-adults=2"


def debug_api():
    options = webdriver.ChromeOptions()
    options.binary_location = "/usr/bin/chromium"
    options.add_argument("--no-sandbox")
    options.add_argument("--disable-dev-shm-usage")
    options.add_argument("--headless")
    # Enable performance logging to capture network requests
    options.set_capability("goog:loggingPrefs", {"performance": "ALL"})

    driver = webdriver.Chrome(options=options)

    try:
        print("1. Loading page...")
        driver.get(BASE_URL)
        time.sleep(8)

        # First, extract more info about the API from page source
        source = driver.page_source
        
        print("\n2. Looking for API config in page source...")
        # Search for JSON config objects
        import re
        
        # Find anything that looks like API config
        for pattern in [
            r'"searchUrl"\s*:\s*"([^"]+)"',
            r'"apiUrl"\s*:\s*"([^"]+)"',
            r'"search_page_url"\s*:\s*"([^"]+)"',
            r'"baseUrl"\s*:\s*"([^"]+)"',
            r'/api/[a-zA-Z]+',
        ]:
            matches = re.findall(pattern, source)
            if matches:
                print(f"   Pattern '{pattern}': {matches[:5]}")

        # Try clicking the arrival date button
        print("\n3. Clicking arrival date button...")
        arrival_btn = driver.find_element(By.CSS_SELECTOR, "#dateAreaWrapper button:first-of-type")
        print(f"   Button text: {arrival_btn.text!r}")
        arrival_btn.click()
        time.sleep(2)

        # Check what appeared (calendar?)
        print("\n4. Calendar elements after clicking arrival:")
        calendar = driver.find_elements(By.CSS_SELECTOR, ".datepicker, .calendar, [class*='calendar'], [class*='datepicker'], [class*='picker']")
        for el in calendar:
            cls = el.get_attribute("class")
            print(f"   class={cls!r} tag={el.tag_name}")
            # Print inner HTML snippet
            inner = el.get_attribute("innerHTML")[:500]
            print(f"   HTML: {inner[:300]}")

        # Look for day cells in any calendar
        print("\n5. Looking for clickable day cells:")
        day_cells = driver.find_elements(By.CSS_SELECTOR, "td[data-date], .day, [class*='day'], .datepicker td")
        print(f"   Found {len(day_cells)} day-like elements")
        for cell in day_cells[:10]:
            print(f"   text={cell.text!r} class={cell.get_attribute('class')!r} data-date={cell.get_attribute('data-date')!r}")

        # Try different calendar selectors
        print("\n6. All visible elements in date area:")
        date_wrapper = driver.find_element(By.ID, "dateAreaWrapper")
        all_children = date_wrapper.find_elements(By.CSS_SELECTOR, "*")
        for child in all_children[:30]:
            if child.text.strip():
                print(f"   tag={child.tag_name} class={child.get_attribute('class')!r} text={child.text[:50]!r}")

        # Try capturing network requests
        print("\n7. Capturing XHR/API requests during search...")
        
        # Let's try a different approach: use the URL with hash parameters
        # CityBreak sometimes uses hash-based routing
        test_urls = [
            "https://boka.bjursas.com/stays?gc-0-adults=2&gc-0-from=2026-04-20&gc-0-to=2026-04-21",
            "https://boka.bjursas.com/stays#from=2026-04-20&to=2026-04-21&adults=2",
            "https://boka.bjursas.com/api/search?from=2026-04-20&to=2026-04-21&adults=2",
            "https://boka.bjursas.com/search/results?gc-0-adults=2&gc-0-from=2026-04-20&gc-0-to=2026-04-21",
        ]
        
        for url in test_urls:
            print(f"\n   Testing: {url[:80]}")
            driver.get(url)
            time.sleep(3)
            title = driver.title
            current_url = driver.current_url
            
            # Check if date is set
            try:
                arrival_btn = driver.find_element(By.CSS_SELECTOR, "#dateAreaWrapper button:first-of-type")
                departure_btn = driver.find_elements(By.CSS_SELECTOR, "#dateAreaWrapper button")[1]
                print(f"   Arrival: {arrival_btn.text!r}  Departure: {departure_btn.text!r}")
            except:
                print(f"   Title: {title}")
                # Print beginning of page
                body = driver.find_element(By.TAG_NAME, "body").text[:200]
                print(f"   Body: {body[:200]!r}")

        # Try to get network logs
        print("\n8. Network requests containing 'api' or 'search':")
        try:
            logs = driver.get_log("performance")
            for log_entry in logs:
                msg = json.loads(log_entry["message"])
                method = msg.get("message", {}).get("method", "")
                if method == "Network.requestWillBeSent":
                    url = msg["message"]["params"]["request"]["url"]
                    if any(x in url.lower() for x in ["api", "search", "availability", "cabin", "stays"]):
                        print(f"   {url[:120]}")
        except Exception as e:
            print(f"   Error reading logs: {e}")

    finally:
        driver.quit()


if __name__ == "__main__":
    debug_api()
