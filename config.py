"""Configuration file for Björsäs tracker."""

from datetime import datetime

# ==================== Booking Dates ====================
# The dates to monitor for availability
CHECK_IN_DATE = "2027-02-20"
CHECK_OUT_DATE = "2027-03-07"
GUESTS = 2
# CHECK_IN_DATE = "2026-05-20"
# CHECK_OUT_DATE = "2026-05-27"
# GUESTS = 2

# ==================== Notifications ====================
# Who to notify about new accommodations
NOTIFICATION_EMAIL = "cimonrydstedt@gmail.com"

# Email configuration (can be overridden by .env)
SMTP_SERVER = "smtp.gmail.com"
SMTP_PORT = 587

# ==================== Scheduling ====================
# How often to check for availability (in minutes)
CHECK_INTERVAL_MINUTES = 60

# Optional: Use cron schedule instead of interval
# Examples:
#   "0 9 * * *"  = Daily at 9:00 AM
#   "0 */6 * * *" = Every 6 hours
#   "30 8,14,20 * * *" = At 8:30 AM, 2:30 PM, 8:30 PM
# Set to None to use CHECK_INTERVAL_MINUTES instead
CRON_SCHEDULE = None

# Daily summary email hour (0-23). A summary is sent every day at this hour
# even if nothing is available. Set to None to disable daily summaries.
DAILY_SUMMARY_HOUR = 9  # 9:00 AM

# ==================== Scraping ====================
# Accommodations to exclude (will not trigger notifications)
EXCLUDED_ACCOMMODATIONS = [
    "campingplatser",
    "camping",
]

# Website to scrape
BASE_URL = "https://boka.bjursas.com/stays"

# Selenium/Browser settings
HEADLESS_MODE = True  # Run Chrome in headless mode (no window)
SCRAPER_TIMEOUT_SECONDS = 30  # Max time to wait for page load

# ==================== Logging ====================
LOG_FILE = "bjursas_tracker.log"
LOG_LEVEL = "INFO"  # DEBUG, INFO, WARNING, ERROR, CRITICAL
CONSOLE_OUTPUT = True  # Also log to console in addition to file

# ==================== State Management ====================
STATE_FILE = "accommodation_state.json"

# ==================== Advanced ====================
# Minimum time between checks (in seconds) to avoid rate limiting
MIN_REQUEST_DELAY = 5

# User agent for requests
USER_AGENT = "Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36"


if __name__ == "__main__":
    print("Björsäs Tracker Configuration")
    print("=" * 50)
    print(f"Check-in: {CHECK_IN_DATE}")
    print(f"Check-out: {CHECK_OUT_DATE}")
    print(f"Guests: {GUESTS}")
    print(f"Check interval: {CHECK_INTERVAL_MINUTES} minutes")
    print(f"Notification email: {NOTIFICATION_EMAIL}")
    print(f"Excluded: {', '.join(EXCLUDED_ACCOMMODATIONS)}")
