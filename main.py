"""Main scheduler for Björsäs tracker."""

import logging
from apscheduler.schedulers.background import BackgroundScheduler
from apscheduler.triggers.interval import IntervalTrigger
from apscheduler.triggers.cron import CronTrigger
from pathlib import Path

from scraper import check_for_new_availability, load_state
from email_notifier import EmailNotifier
from config import (
    NOTIFICATION_EMAIL,
    CHECK_INTERVAL_MINUTES,
    CRON_SCHEDULE,
    DAILY_SUMMARY_HOUR,
    LOG_FILE,
    LOG_LEVEL,
    CONSOLE_OUTPUT,
)

# Setup logging
log_format = "%(asctime)s - %(name)s - %(levelname)s - %(message)s"
handlers = [
    logging.FileHandler(LOG_FILE),
]
if CONSOLE_OUTPUT:
    handlers.append(logging.StreamHandler())

logging.basicConfig(
    level=getattr(logging, LOG_LEVEL),
    format=log_format,
    handlers=handlers,
)
logger = logging.getLogger(__name__)

# Initialize email notifier
notifier = EmailNotifier()


def check_and_notify() -> None:
    """Check for new availability and send notifications if found."""
    logger.info("=" * 60)
    logger.info("Starting scheduled check...")
    
    try:
        new_availability, all_current = check_for_new_availability()
        
        if new_availability:
            total = sum(len(v) for v in new_availability.values())
            logger.info(f"Found {total} new accommodation(s) across {len(new_availability)} day(s)!")
            
            # Send ONE email with all per-day results
            success = notifier.send_notification(
                recipient_email=NOTIFICATION_EMAIL,
                availability=new_availability,
            )
            
            if success:
                logger.info(f"Notification sent to {NOTIFICATION_EMAIL}")
            else:
                logger.error("Failed to send notification email")
        else:
            logger.info("No new accommodations found this check")
            
    except Exception as e:
        logger.error(f"Error during check: {e}", exc_info=True)
    
    logger.info("=" * 60)


def send_daily_summary() -> None:
    """Send a daily summary email with all current availability."""
    logger.info("=" * 60)
    logger.info("Sending daily summary...")
    
    try:
        all_current = load_state()
        success = notifier.send_summary(
            recipient_email=NOTIFICATION_EMAIL,
            all_availability=all_current,
            subject_prefix="Daily Summary",
        )
        if success:
            logger.info(f"Daily summary sent to {NOTIFICATION_EMAIL}")
        else:
            logger.error("Failed to send daily summary")
    except Exception as e:
        logger.error(f"Error sending daily summary: {e}", exc_info=True)
    
    logger.info("=" * 60)


def start_tracker() -> None:
    """Start the background scheduler."""
    scheduler = BackgroundScheduler()
    
    # Add job with appropriate trigger
    if CRON_SCHEDULE:
        # Use cron schedule
        scheduler.add_job(
            check_and_notify,
            trigger=CronTrigger.from_crontab(CRON_SCHEDULE),
            id="bjursas_check",
            name="Check Björsäs Availability",
            replace_existing=True,
        )
        logger.info(f"Tracker started with cron schedule: {CRON_SCHEDULE}")
    else:
        # Use interval schedule
        scheduler.add_job(
            check_and_notify,
            trigger=IntervalTrigger(minutes=CHECK_INTERVAL_MINUTES),
            id="bjursas_check",
            name="Check Björsäs Availability",
            replace_existing=True,
        )
        logger.info(f"Tracker started. Checking every {CHECK_INTERVAL_MINUTES} minutes")
    
    # Add daily summary job
    if DAILY_SUMMARY_HOUR is not None:
        scheduler.add_job(
            send_daily_summary,
            trigger=CronTrigger(hour=DAILY_SUMMARY_HOUR, minute=0),
            id="bjursas_daily_summary",
            name="Daily Summary Email",
            replace_existing=True,
        )
        logger.info(f"Daily summary scheduled at {DAILY_SUMMARY_HOUR:02d}:00")
    
    scheduler.start()
    logger.info(f"Notifications will be sent to: {NOTIFICATION_EMAIL}")
    logger.info("Press Ctrl+C to stop")
    
    try:
        while True:
            import time
            time.sleep(1)
    except KeyboardInterrupt:
        logger.info("Shutting down tracker...")
        scheduler.shutdown()
        logger.info("Tracker stopped")


def main() -> None:
    """Main entry point."""
    logger.info("Björsäs Booking Tracker Starting")
    logger.info("-" * 60)
    
    # Check if credentials are configured
    if not notifier.sender_email or not notifier.sender_password:
        logger.error(
            "ERROR: Email credentials not configured!\n"
            "Please create a .env file with:\n"
            "  SENDER_EMAIL=your-email@gmail.com\n"
            "  SENDER_PASSWORD=your-app-password\n\n"
            "For Gmail, generate an App Password:\n"
            "  1. Go to https://myaccount.google.com/apppasswords\n"
            "  2. Select 'Mail' and 'Windows Computer' (or your device)\n"
            "  3. Copy the generated password\n"
            "  4. Save it in .env as SENDER_PASSWORD"
        )
        return
    
    # Test email connection
    if not notifier.test_connection():
        logger.error("Failed to connect to email server. Check your credentials.")
        return
    
    # Run one check immediately and send startup email
    logger.info("Running initial check...")
    try:
        new_availability, all_current = check_for_new_availability()
        
        # Always send startup email with current state
        logger.info("Sending startup status email...")
        notifier.send_summary(
            recipient_email=NOTIFICATION_EMAIL,
            all_availability=all_current,
            subject_prefix="Tracker Started",
        )
        
        # Also send alert if there's something new
        if new_availability:
            total = sum(len(v) for v in new_availability.values())
            logger.info(f"Found {total} new accommodation(s)!")
            notifier.send_notification(
                recipient_email=NOTIFICATION_EMAIL,
                availability=new_availability,
            )
    except Exception as e:
        logger.error(f"Error during initial check: {e}", exc_info=True)
    
    # Start the scheduler
    start_tracker()


if __name__ == "__main__":
    main()

