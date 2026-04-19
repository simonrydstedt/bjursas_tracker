"""Scraper for Björsäs booking site to check accommodation availability."""

import json
import logging
import time
from datetime import datetime, timedelta
from pathlib import Path
from typing import Dict, Set

from selenium import webdriver
from selenium.webdriver.common.by import By
from bs4 import BeautifulSoup

from config import (
    CHECK_IN_DATE,
    CHECK_OUT_DATE,
    STATE_FILE,
    HEADLESS_MODE,
    BASE_URL,
    USER_AGENT,
)

logger = logging.getLogger(__name__)

# Type alias: date string -> set of accommodation names
DailyAvailability = Dict[str, Set[str]]


def load_state() -> DailyAvailability:
    """Load previously seen availability per day."""
    state_path = Path(STATE_FILE)
    if state_path.exists():
        with open(state_path, "r") as f:
            data = json.load(f)
            # Handle old format (list) by discarding it
            if isinstance(data, list):
                return {}
            # Convert lists back to sets
            return {date: set(accs) for date, accs in data.items()}
    return {}


def save_state(availability: DailyAvailability) -> None:
    """Save current availability per day to state file."""
    state_path = Path(STATE_FILE)
    # Convert sets to lists for JSON serialization
    data = {date: list(accs) for date, accs in availability.items()}
    with open(state_path, "w") as f:
        json.dump(data, f, indent=2)


def get_chrome_options():
    """Configure Chrome options for Selenium."""
    options = webdriver.ChromeOptions()
    options.binary_location = "/usr/bin/chromium"
    options.add_argument("--no-sandbox")
    options.add_argument("--disable-dev-shm-usage")
    options.add_argument("--disable-blink-features=AutomationControlled")
    options.add_argument(f"user-agent={USER_AGENT}")
    if HEADLESS_MODE:
        options.add_argument("--headless")
    return options


def scrape_single_night(driver, check_in: str, check_out: str) -> Set[str]:
    """
    Scrape available accommodations for a single night.

    Args:
        driver: Selenium WebDriver (reused across calls)
        check_in: Check-in date "YYYY-MM-DD"
        check_out: Check-out date "YYYY-MM-DD"

    Returns:
        Set of available accommodation names (excluding campingplatser)
    """
    url = (
        f"{BASE_URL}"
        f"?gc-0-adults=2"
        f"&start={check_in}"
        f"&end={check_out}"
    )

    logger.info(f"  Checking {check_in} → {check_out}")
    driver.get(url)
    time.sleep(8)  # Let the JS-heavy page render

    html = driver.page_source
    soup = BeautifulSoup(html, "html.parser")
    return extract_accommodations(soup)


def scrape_all_dates(start_date: str, end_date: str) -> DailyAvailability:
    """
    Scrape availability for every single night in the date range.
    Uses one browser session for all dates to be efficient.

    Args:
        start_date: First check-in date "YYYY-MM-DD"
        end_date: Last check-out date "YYYY-MM-DD"

    Returns:
        Dict mapping each date to a set of available accommodation names.
    """
    availability: DailyAvailability = {}
    driver = None

    try:
        options = get_chrome_options()
        driver = webdriver.Chrome(options=options)

        start = datetime.strptime(start_date, "%Y-%m-%d")
        end = datetime.strptime(end_date, "%Y-%m-%d")
        current = start

        total_nights = (end - start).days
        logger.info(f"Checking {total_nights} nights from {start_date} to {end_date}")

        while current < end:
            next_day = current + timedelta(days=1)
            ci = current.strftime("%Y-%m-%d")
            co = next_day.strftime("%Y-%m-%d")

            accs = scrape_single_night(driver, ci, co)
            if accs:
                availability[ci] = accs
                logger.info(f"    Found: {', '.join(sorted(accs))}")
            else:
                logger.info(f"    No non-camping availability")

            current = next_day

        return availability

    except Exception as e:
        logger.error(f"Error during scraping: {e}")
        return availability
    finally:
        if driver:
            driver.quit()


def extract_accommodations(soup: BeautifulSoup) -> Set[str]:
    """
    Extract accommodation names from the page HTML.
    Filters out "campingplatser".

    The site uses /cabindetail/<id>/<slug> URLs. We extract the unique
    accommodation name from the slug to avoid duplicates and junk text.
    """
    import re
    accommodations = set()
    seen_ids = set()

    for link in soup.find_all("a", href=True):
        href = link.get("href", "")
        # Match /cabindetail/<id>/<slug>
        match = re.search(r"/cabindetail/(\d+)/([^?#]+)", href)
        if not match:
            continue

        cabin_id = match.group(1)
        slug = match.group(2)  # e.g. "komfort-premium", "campingplatser-drop-n32-n37"

        # Skip if we already processed this accommodation
        if cabin_id in seen_ids:
            continue
        seen_ids.add(cabin_id)

        # Skip campingplatser
        if "campingplatser" in slug.lower() or "camping" in slug.lower():
            continue

        # Convert slug to readable name: "komfort-bastu-balkong" -> "Komfort bastu & balkong"
        name = slug.replace("-", " ").strip().title()
        accommodations.add(name)

    return accommodations


def check_for_new_availability() -> tuple[DailyAvailability, DailyAvailability]:
    """
    Check every night in the date range for new availability.

    Returns:
        Tuple of (new_availability, all_current_availability).
        new_availability: dates with NEW accommodations not seen before.
        all_current_availability: the full current state.
    """
    logger.info(f"Checking availability for each night: {CHECK_IN_DATE} to {CHECK_OUT_DATE}")

    current = scrape_all_dates(CHECK_IN_DATE, CHECK_OUT_DATE)
    previous = load_state()

    # Find what's new: dates with accommodations not previously seen
    new_availability: DailyAvailability = {}
    for date, accs in current.items():
        prev_accs = previous.get(date, set())
        new_accs = accs - prev_accs
        if new_accs:
            new_availability[date] = new_accs

    # Save full current state
    save_state(current)

    if new_availability:
        total = sum(len(v) for v in new_availability.values())
        logger.info(f"New availability found: {total} accommodation(s) across {len(new_availability)} day(s)")
        for date, accs in sorted(new_availability.items()):
            logger.info(f"  {date}: {', '.join(sorted(accs))}")
    else:
        logger.info("No new availability found")

    return new_availability, current


if __name__ == "__main__":
    new, all_current = check_for_new_availability()
    if all_current:
        print("Current availability:")
        for date, accs in sorted(all_current.items()):
            print(f"  {date}: {', '.join(sorted(accs))}")
    if new:
        print("\nNEW since last check:")
        for date, accs in sorted(new.items()):
            print(f"  {date}: {', '.join(sorted(accs))}")
    else:
        print("\nNo new accommodations since last check")
