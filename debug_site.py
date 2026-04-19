"""Debug script to investigate the Björsäs booking site structure."""

import time
import json
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

BASE_URL = "https://boka.bjursas.com/stays?gc-0-adults=2"


def debug_site():
    options = webdriver.ChromeOptions()
    options.binary_location = "/usr/bin/chromium"
    options.add_argument("--no-sandbox")
    options.add_argument("--disable-dev-shm-usage")
    options.add_argument("--headless")

    driver = webdriver.Chrome(options=options)

    try:
        print("1. Loading page...")
        driver.get(BASE_URL)
        time.sleep(8)

        print(f"   Title: {driver.title}")
        print(f"   URL: {driver.current_url}")

        # Find all input elements
        print("\n2. All input elements:")
        inputs = driver.find_elements(By.TAG_NAME, "input")
        for i, inp in enumerate(inputs):
            print(f"   [{i}] type={inp.get_attribute('type')!r} "
                  f"name={inp.get_attribute('name')!r} "
                  f"id={inp.get_attribute('id')!r} "
                  f"class={inp.get_attribute('class')!r} "
                  f"value={inp.get_attribute('value')!r} "
                  f"placeholder={inp.get_attribute('placeholder')!r}")

        # Find all buttons
        print("\n3. All button elements:")
        buttons = driver.find_elements(By.TAG_NAME, "button")
        for i, btn in enumerate(buttons):
            print(f"   [{i}] text={btn.text!r} "
                  f"type={btn.get_attribute('type')!r} "
                  f"class={btn.get_attribute('class')!r}")

        # Find date-related elements
        print("\n4. Elements with 'date' in attributes:")
        date_els = driver.find_elements(By.CSS_SELECTOR, "[class*='date'], [class*='Date'], [id*='date'], [id*='Date'], [data-date], [class*='ankomst'], [class*='avresa'], [class*='checkin'], [class*='checkout']")
        for i, el in enumerate(date_els):
            print(f"   [{i}] tag={el.tag_name} "
                  f"class={el.get_attribute('class')!r} "
                  f"id={el.get_attribute('id')!r} "
                  f"text={el.text[:80]!r}")

        # Find elements with 'SÖK' (search button)
        print("\n5. Elements containing 'SÖK' or 'Sök':")
        all_elements = driver.find_elements(By.XPATH, "//*[contains(text(),'SÖK') or contains(text(),'Sök')]")
        for i, el in enumerate(all_elements):
            print(f"   [{i}] tag={el.tag_name} "
                  f"class={el.get_attribute('class')!r} "
                  f"text={el.text[:80]!r}")

        # Find elements with 'Ankomst' / 'Avresa'
        print("\n6. Elements containing 'Ankomst' or 'Avresa':")
        all_elements = driver.find_elements(By.XPATH, "//*[contains(text(),'Ankomst') or contains(text(),'Avresa')]")
        for i, el in enumerate(all_elements):
            print(f"   [{i}] tag={el.tag_name} "
                  f"class={el.get_attribute('class')!r} "
                  f"id={el.get_attribute('id')!r} "
                  f"text={el.text[:100]!r}")

        # Look for form elements
        print("\n7. Form elements:")
        forms = driver.find_elements(By.TAG_NAME, "form")
        for i, form in enumerate(forms):
            print(f"   [{i}] action={form.get_attribute('action')!r} "
                  f"method={form.get_attribute('method')!r} "
                  f"class={form.get_attribute('class')!r}")

        # Look for select elements
        print("\n8. Select elements:")
        selects = driver.find_elements(By.TAG_NAME, "select")
        for i, sel in enumerate(selects):
            print(f"   [{i}] name={sel.get_attribute('name')!r} "
                  f"id={sel.get_attribute('id')!r} "
                  f"class={sel.get_attribute('class')!r}")

        # Dump a snippet of the search bar area HTML
        print("\n9. Search/filter area HTML (first 3000 chars):")
        try:
            # Try to find the search/filter section
            search_area = driver.find_element(By.CSS_SELECTOR, "header, .search, .filter, [class*='search'], [class*='filter'], [class*='booking']")
            print(search_area.get_attribute("outerHTML")[:3000])
        except:
            print("   Could not find search area by common selectors")

        # Try to dump the accommodation cards to see if there's availability info
        print("\n10. Checking accommodation cards for availability indicators:")
        links = driver.find_elements(By.CSS_SELECTOR, "a[href*='cabindetail']")
        seen_hrefs = set()
        for link in links:
            href = link.get_attribute("href")
            if href in seen_hrefs:
                continue
            seen_hrefs.add(href)
            parent = link.find_element(By.XPATH, "./..")
            grandparent = parent.find_element(By.XPATH, "./..")
            classes = grandparent.get_attribute("class") or ""
            style = grandparent.get_attribute("style") or ""
            opacity = driver.execute_script("return window.getComputedStyle(arguments[0]).opacity", grandparent)
            display = driver.execute_script("return window.getComputedStyle(arguments[0]).display", grandparent)
            text = link.text[:50]
            print(f"   {text:50s} | opacity={opacity} display={display} classes={classes[:60]}")

        # Check if page uses any JS framework state
        print("\n11. Checking for JS state/data:")
        try:
            state = driver.execute_script("return JSON.stringify(window.__NEXT_DATA__ || window.__NUXT__ || {}).substring(0, 1000)")
            print(f"   JS state: {state[:500]}")
        except:
            print("   No common JS state found")

        # Network / XHR - check for API patterns
        print("\n12. Checking for citybreak/visit API patterns in page source:")
        source = driver.page_source
        for pattern in ["api.", "citybreak", "graphql", "/search", "/availability", "online.citybreak", "v3/", "v2/"]:
            if pattern.lower() in source.lower():
                # Find context around it
                idx = source.lower().index(pattern.lower())
                snippet = source[max(0,idx-50):idx+100]
                print(f"   Found '{pattern}': ...{snippet}...")

    finally:
        driver.quit()


if __name__ == "__main__":
    debug_site()
